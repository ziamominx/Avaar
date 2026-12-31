"""V5 lower-face artifact classifier. Scores do not measure human realism."""
from pathlib import Path
import cv2,numpy as np,json
ROOT=Path(__file__).resolve().parents[2]
PROFILE=ROOT/'models'/'v5-local'
WEIGHTS=PROFILE/'visual-quality.npz'

def patches(path,cache,length):
    cap=cv2.VideoCapture(str(path))
    try:
        i=0
        while True:
            ok,image=cap.read()
            if not ok: break
            j=i%length
            if j%50==0:
                with np.load(cache/f'{j}.npz',allow_pickle=False) as data:
                    positions=data['positions']
            x,y,r,b,cx,cy,span=positions[j%50]
            if not (x<cx<r and y<cy<b and .18*(r-x)<span<.73*(r-x)):
                raise ValueError('Unreliable mouth tracking')
            side=round(.86*(r-x))
            crop=cv2.getRectSubPix(image,(side,side),(float(cx),float(cy+.065*(r-x))))
            yield cv2.resize(crop,(128,128),interpolation=cv2.INTER_AREA)
            i+=1
    finally:
        cap.release()

def features(im):
    gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype('float32')
    lip=np.s_[35:75,30:98]
    chin=np.s_[80:104,36:92]
    lap=cv2.Laplacian(gray,cv2.CV_32F)
    red=im[:,:,2].astype(float)-im[:,:,1]
    return [np.log1p(lap[lip].std()),np.log1p(lap[chin].std()),
            np.log1p(gray[lip].std()),np.log1p(gray[chin].std()),
            np.median(red[lip])-np.median(red[chin]),
            np.percentile(abs(np.diff(gray[28:105,27:100],axis=0)),99),
            np.percentile(abs(np.diff(gray[28:105,27:100],axis=1)),99)]

def variants(im):
    yield im
    yield cv2.GaussianBlur(im,(15,15),3)
    red=im.copy()
    red[35:75,30:98,2]=cv2.add(red[35:75,30:98,2],45)
    yield red
    yield cv2.addWeighted(im,3.5,cv2.GaussianBlur(im,(7,7),1.6),-2.5,0)
    seam=im.copy()
    seam[72:85,25:103]=cv2.add(np.roll(seam[72:85,25:103],22,axis=1),50)
    yield seam

def score(x,m):
    return np.abs((x-m['center'])/m['scale'])@m['coef']+m['bias']

def train():
    from sklearn.linear_model import LogisticRegression
    data=np.array([[features(v) for v in variants(im)] for im in
                   patches(PROFILE/'approved.mp4',PROFILE/'faces-v1',100000)])
    split=int(.75*len(data))
    samples=data[:split]
    center=np.median(samples[:,0],axis=0)
    scale=np.maximum(samples[:,0].std(axis=0),.1)
    x=np.abs((samples-center)/scale)
    labels=np.tile([0,1,1,1,1],split)
    model=LogisticRegression(class_weight='balanced',max_iter=500).fit(x.reshape(len(labels),-1),labels)
    m=dict(center=center,scale=scale,coef=model.coef_[0],bias=model.intercept_[0])
    m['limit']=max(0.,float(score(samples[:,0],m).max())+.5)
    print('training frames',split,'held out',len(data)-split,'flagged by variant',
          (score(data[split:],m)>m['limit']).sum(axis=0))
    np.savez(WEIGHTS,**m)

def validate(path,cache,length,expected,report):
    with np.load(WEIGHTS,allow_pickle=False) as model:
        x=np.asarray([features(im) for im in patches(path,cache,length)])
        if len(x)!=expected: raise ValueError('Incomplete V5 video')
        flags=score(x,model)>model['limit']
    run=longest=0
    for bad in flags:
        run=run+1 if bad else 0
        longest=max(longest,run)
    passed=longest<5 and flags.mean()<=.10
    result=dict(frames=len(x),flagged=int(flags.sum()),longest_run=longest,passed=bool(passed))
    report.write_text(json.dumps(result))
    if not passed: raise ValueError('Persistent lower-face artifacts detected. Export held back.')
    return result

if __name__=='__main__':
    train()
    for name,path,n in [('approved',PROFILE/'approved.mp4',107),('changed',ROOT/'audit/v5-default/new/output.mp4',125)]:
        print(name,validate(path,PROFILE/'faces-v1',n,n,ROOT/'audit/v5-quality'/f'{name}.json'))
