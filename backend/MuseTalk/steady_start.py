"""Skip a high-motion opening only when enough continuous footage remains."""
import cv2
import numpy as np

def steady_start(video, fps, length, needed):
    step=max(1,round(fps/5))
    limit=min(round(8*fps),length-max(needed,round(4*fps))-step)
    if limit<fps: return 0
    n=max(5,round(2.4*fps/step))
    cap=cv2.VideoCapture(str(video))
    prev=None
    motion=[]
    try:
        for i in range(limit+n*step+1):
            if not cap.grab(): return 0
            if i%step: continue
            ok,frame=cap.retrieve()
            if not ok: return 0
            gray=cv2.cvtColor(cv2.resize(frame,(96,54),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)
            region=gray[:37,10:86]
            if prev is not None:
                motion.append(float(cv2.absdiff(region,prev).mean()))
            prev=region
    finally:
        cap.release()
    scores=np.convolve(motion,np.ones(n)/n,'valid')
    if scores[0]<8 or scores.min()>.6*scores[0]: return 0
    return int(np.flatnonzero(scores<=scores.min()*1.22+.5)[0])*step
