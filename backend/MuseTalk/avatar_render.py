"""Streaming MuseTalk 1.5 for a single immutable local recording."""
import os, sys, subprocess, json, time
from pathlib import Path
import cv2
import numpy as np
import torch
from render_progress import report
from realism import finish, stable_boxes

BLOCK = 50
MODELS = Path(__file__).resolve().parent/'models'

def prepare(frames, vae, path):
    from musetalk.utils.preprocessing import get_landmark_and_bbox
    mouths=[]
    boxes,_=get_landmark_and_bbox(frames,lazy=True,mouth_centers=mouths)
    codes=[]
    final=[]
    for image,box,lip in zip(frames,stable_boxes(boxes),mouths):
        x,y,r,b=map(int,box)
        if r<=x or b<=y or lip is None:
            raise ValueError("A face was lost. Choose one speaker with an unobstructed mouth.")
        b=min(b+10,image.shape[0])
        crop=cv2.resize(image[y:b,x:r],(256,256),interpolation=cv2.INTER_LANCZOS4)
        codes.append(vae.get_latents_for_unet(crop).cpu().numpy()[0])
        final.append([x,y,r,b,*lip])
    if len(codes)!=len(frames):
        raise ValueError("Face tracking incomplete")
    tmp=path.with_suffix('.tmp')
    with tmp.open('wb') as f:
        np.savez(f,features=np.stack(codes),positions=np.asarray(final))
    tmp.replace(path)

def load_block(path,n):
    if path.exists():
        try:
            with np.load(path,allow_pickle=False) as data:
                codes=data['features']
                info=data['positions']
            if codes.shape==(n,8,32,32) and info.shape==(n,7):
                return codes,info
        except (ValueError,KeyError,OSError,EOFError):
            pass
    return None

def frames(video,total,start_frame=0):
    cap=cv2.VideoCapture(str(video))
    try:
        if start_frame:
            cap.set(cv2.CAP_PROP_POS_FRAMES,start_frame)
        for i in range(total):
            ok,frame=cap.read()
            if not ok: raise ValueError(f"Unable to read recording at frame {i}")
            yield frame
    finally:
        cap.release()

@torch.no_grad()
def render(video,audio,target,folder):
    from musetalk.models.vae import VAE
    from musetalk.models.unet import UNet, PositionalEncoding
    from musetalk.utils.audio_processor import AudioProcessor
    from transformers import WhisperModel
    start=time.monotonic()
    cap=cv2.VideoCapture(str(video))
    fps=cap.get(cv2.CAP_PROP_FPS)
    length=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width,height=[int(cap.get(k)) for k in (cv2.CAP_PROP_FRAME_WIDTH,cv2.CAP_PROP_FRAME_HEIGHT)]
    cap.release()
    if not (length and width and height and 1<=fps<=120): raise ValueError("Invalid MP4 video")
    device=torch.device('cuda')
    processor=AudioProcessor(feature_extractor_path=str(MODELS/'whisper'))
    whisper=WhisperModel.from_pretrained(str(MODELS/'whisper')).half().to(device).eval()
    features,size=processor.get_audio_feature(str(audio))
    chunks=processor.get_whisper_chunk(features,device,torch.float16,whisper,size,fps=fps)
    del whisper,features
    torch.cuda.empty_cache()
    total=len(chunks)
    from steady_start import steady_start
    # Keep a fixed timeline for saved avatars. Only choose a start for a fresh upload.
    fresh_upload = folder.resolve() == Path(os.environ['AVAAR_JOB_DIR']).resolve()
    start_frame = steady_start(video,fps,length,total) if fresh_upload else 0
    length-=start_frame
    cache=folder/(f'faces-v1-start-{start_frame}' if start_frame else 'faces-v1')
    cache.mkdir(exist_ok=True)
    vae=VAE(model_path=str(MODELS/'sd-vae'),use_float16=True)
    vae.vae.half().to(device).eval()

    steps=torch.tensor([0],device=device)
    needed=min(length,total)
    hits=0
    # Decode only uncached blocks. A longer script extends the cache.
    cap=cv2.VideoCapture(str(video))
    try:
        for offset in range(0,needed,BLOCK):
            count=min(BLOCK,length-offset)
            path=cache/f'{offset}.npz'
            if load_block(path,count) is not None:
                hits+=min(count,needed-offset)
                continue
            report("Preparing avatar",offset,needed,22,60)
            if int(cap.get(cv2.CAP_PROP_POS_FRAMES))!=offset+start_frame:
                cap.set(cv2.CAP_PROP_POS_FRAMES,offset+start_frame)
            batch=[]
            for _ in range(count):
                ok,im=cap.read()
                if not ok: raise ValueError("Incomplete MP4 recording")
                batch.append(im)
            os.environ['AVAAR_TRACK_RANGE']=f'{offset},{needed}'
            prepare(batch,vae,path)
            del batch
    finally:
        cap.release()
    # Do not hold detection and generation models on the GPU together.
    if hits < needed:
        import gc
        from musetalk.utils import preprocessing
        preprocessing.fa = preprocessing.fan = preprocessing.model = None
        gc.collect()
        torch.cuda.empty_cache()
    report("Loading animation model",0,total,60,60)
    unet=UNet(unet_config=str(MODELS/'musetalkV15/musetalk.json'),
              model_path=str(MODELS/'musetalkV15/unet.pth'),device=device)
    unet.model.eval()
    pe=PositionalEncoding(384).half().to(device).eval()
    prepared=time.monotonic()
    command=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{width}x{height}',
        '-framerate',str(fps),'-i','pipe:0','-i',str(audio),'-map','0:v:0','-map','1:a:0',
        '-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-c:v','libx264','-threads','4','-preset','medium',
        '-crf','14','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(target)]
    proc=subprocess.Popen(command,stdin=subprocess.PIPE)
    try:
        active=-1
        batch_size=1 if torch.cuda.mem_get_info()[0] < 800*1024**2 else 2
        for i in range(0,total,batch_size):
            report("Animating frames",i,total,60,98)
            ids=list(range(i,min(i+batch_size,total)))
            batch=[]
            for j in ids:
                index=j%length
                if index==0: stream=frames(video,needed,start_frame)
                offset=index//BLOCK*BLOCK
                if offset!=active:
                    codes,positions=load_block(cache/f'{offset}.npz',min(BLOCK,length-offset))
                    active=offset
                batch.append((next(stream),positions[index-offset],codes[index-offset]))
            inputs=torch.from_numpy(np.stack([item[2] for item in batch])).to(device)
            pred=unet.model(inputs,steps,encoder_hidden_states=pe(chunks[i:i+len(batch)])).sample
            for (image,meta,_),face in zip(batch,vae.decode_latents(pred)):
                x,y,r,b=map(int,meta[:4])
                composite=image.copy()
                composite[y:b,x:r]=cv2.resize(face.astype(np.uint8),(r-x,b-y),interpolation=cv2.INTER_CUBIC)
                output=finish(image,composite,(x,y,r,b),meta[4:])
                proc.stdin.write(output.tobytes())
        report("Exporting MP4",1,1,98,99)
        proc.stdin.close()
        if proc.wait(): raise RuntimeError("MP4 encoder failed")
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait()
    from v5_quality import PROFILE, validate
    quality=None
    if folder.resolve()==PROFILE.resolve():
        report("Checking V5 face detail",0,1,99,99)
        quality=validate(target,cache,length,total,Path(os.environ['AVAAR_JOB_DIR'])/'quality.json')
    metrics=dict(visual_check=quality,start_frame=start_frame,batch_size=batch_size,reused_frames=hits,source_frames=needed,frames=total,setup_seconds=round(prepared-start,2),
                 render_seconds=round(time.monotonic()-prepared,2))
    (Path(os.environ['AVAAR_JOB_DIR'])/'performance.json').write_text(json.dumps(metrics))

if __name__=='__main__':
    render(*map(Path,sys.argv[1:]))
