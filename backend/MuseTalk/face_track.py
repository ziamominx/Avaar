"""Short-range feature tracking with a fresh detector anchor at least every 10 frames."""
import cv2
import numpy as np

class FaceTrack:
    def __init__(self):
        self.gray = None
        self.age = 0
    def anchor(self, image, box, lips):
        self.gray = None
        if lips is None or box[2]-box[0]<90: return
        self.box = np.array(box,dtype=float)
        self.lips = np.array(lips,dtype=float)
        self.gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        self.age = 0
    def predict(self, image):
        if self.gray is None or self.age>=9: return None
        gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
        if gray.shape!=self.gray.shape: return None
        x,y,r,b=self.box.astype(int)
        w,h=r-x,b-y
        mask=np.zeros_like(gray)
        mask[max(0,y):y+int(.6*h),max(0,x+w//8):r-w//8]=255
        src=cv2.goodFeaturesToTrack(self.gray,100,.008,6,mask=mask)
        if src is None or len(src)<18: return None
        dst,ok,err=cv2.calcOpticalFlowPyrLK(self.gray,gray,src,None,winSize=(19,19),maxLevel=2)
        back,valid,_=cv2.calcOpticalFlowPyrLK(gray,self.gray,dst,None,winSize=(19,19),maxLevel=2)
        keep=(ok.ravel()==1)&(valid.ravel()==1)&(err.ravel()<13)&(np.linalg.norm(back-src,axis=2).ravel()<.8)
        if keep.sum()<max(16,len(src)*.6): return None
        A,inliers=cv2.estimateAffinePartial2D(src[keep],dst[keep],ransacReprojThreshold=1.7)
        if A is None or inliers.mean()<.75: return None
        scale=np.linalg.norm(A[0,:2])
        if not .985<scale<1.015 or abs(A[0,1])>.028: return None
        center=np.array([(x+r)/2,(y+b)/2,1.])
        shift=A@center-center[:2]
        if np.linalg.norm(shift)>.04*w:return None
        box=self.box+np.tile(shift,2)+(scale-1)*np.array([-w,-h,w,h])/2
        if min(box[:2])<0 or box[2]>=gray.shape[1] or box[3]>=gray.shape[0]:return None
        lips=np.r_[A@np.r_[self.lips[:2],1],self.lips[2]*scale]
        # Track between consecutive frames while retaining the ten-frame reset.
        self.gray,self.box,self.lips=gray,box,lips
        self.age+=1
        return tuple(np.rint(box).astype(int)),tuple(lips)
