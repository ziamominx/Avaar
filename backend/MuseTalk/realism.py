"""Stabilize detector noise and keep source detail around the generated mouth."""
import numpy as np
import cv2

def stable_boxes(boxes):
    result = list(boxes)
    for i in range(1,len(boxes)-1):
        triplet = np.array(boxes[i-1:i+2],dtype=np.float32)
        width = triplet[1,2]-triplet[1,0]
        # Never interpolate across missing detections, cuts or rapid motion.
        if width > 0 and np.max(abs(triplet-triplet[1])) < width*.035:
            result[i] = tuple(map(int,np.rint(triplet.mean(axis=0))))
    return result

def finish(source, composite, box, lips):
    if lips is None:
        return composite
    x,y,right,bottom = map(int,box)
    h,w = bottom-y,right-x
    cx,cy,span = lips
    if not (.18*w < span < .73*w and x < cx < right and y < cy < bottom):
        return composite
    crop = composite[y:bottom,x:right].astype(np.float32)
    original = source[y:bottom,x:right].astype(np.float32)
    yy,xx = np.ogrid[y:bottom,x:right]
    # Preserve all generated lip motion. Feather to original skin before jaw edges.
    # Broad falloff like the original preview, with less change at the chin.
    radius = np.hypot((xx-cx)/max(.365*w,.91*span),(yy-cy-.021*h)/(.247*h))
    edge = np.minimum(np.minimum(xx-x,right-1-xx),np.minimum(yy-y,bottom-1-yy))
    weight = np.clip(np.minimum((1-radius)/.45,edge/max(1,.06*w)),0,1).astype(np.float32)[...,None]
    weight = weight*weight*(3-2*weight)
    ring = (radius>.68) & (radius<.91)
    delta = np.median(original[ring]-crop[ring],axis=0).clip(-9,9) if ring.any() else 0
    enhanced = crop + delta
    # Keep skin detail away from the lips without copying the old mouth.
    texture = original-cv2.GaussianBlur(original,(0,0),max(.8,w/300))
    skin = np.clip((radius-.57)/.22,0,1).astype(np.float32)[...,None]
    enhanced += skin*np.clip(texture,-4,4)
    # Temper saturated synthetic lip reds without sharpening the teeth.
    enhanced[...,2] -= np.clip((enhanced[...,2]-enhanced[...,1]-26)*.22,0,7)
    result = source.copy()
    result[y:bottom,x:right] = np.rint(original + weight*(enhanced-original)).clip(0,255).astype(np.uint8)
    return result
