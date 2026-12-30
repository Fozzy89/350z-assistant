"""Find the 'always replace' symbol (white X in a black disc) in every manual drawing.
Writes .tmp/new_marks.json {page label: [[x,y,score],...]} (points, from the top left)"""
import sys,json,re,warnings; warnings.filterwarnings('ignore')
import numpy as np, cv2, pymupdf as fitz
from pathlib import Path
import time
cv2.setNumThreads(1); Z=3; TH=0.72
ref=None
def tmpl():
    p=fitz.open('sources/fsm-2007/RSU.pdf')[6]
    m=p.get_pixmap(matrix=fitz.Matrix(8,8),colorspace=fitz.csGRAY,clip=fitz.Rect(136,205.5,149.5,219))
    return np.frombuffer(m.samples,np.uint8).reshape(m.h,m.stride)[:,:m.w].copy()
def gray(p,z):
    m=p.get_pixmap(matrix=fitz.Matrix(z,z),colorspace=fitz.csGRAY); a=np.frombuffer(m.samples,np.uint8).reshape(m.h,m.stride)[:,:m.w]
    return a[:,:int(a.shape[1]*.93)]
def corr(a,t):
    # flat areas have no variance and give meaningless scores: blank them out
    c=cv2.matchTemplate(a,t,cv2.TM_CCOEFF_NORMED); n=t.shape[0]; f=a.astype(np.float32)
    m=cv2.blur(f,(n,n),anchor=(0,0)); v=cv2.blur(f*f,(n,n),anchor=(0,0))-m*m
    c[(v[:c.shape[0],:c.shape[1]]<900)|~np.isfinite(c)|(c>1.001)]=0
    return c
def job(a):
    """One page range of one section. A coarse look at low resolution first, then the exact match only where needed."""
    f,lo,hi=a; T=tmpl(); d=fitz.open(f); res={}; s=Path(f).stem; C=1.5
    TS=[cv2.resize(T,(n,n),interpolation=cv2.INTER_AREA) for n in (32,36,40,44)]
    TC=[cv2.resize(T,(n,n),interpolation=cv2.INTER_AREA) for n in (17,20)]
    for i in range(lo,min(hi,len(d))):
        p=d[i]
        if not p.get_images() and len(p.get_drawings())<40: continue
        g=gray(p,C); spots=[]
        for t in TC:
            c=corr(g,t); ys,xs=np.where((c>0.5)&(c>=cv2.dilate(c,np.ones((7,7))))); spots+=[(x+t.shape[0]/2,y+t.shape[0]/2) for x,y in zip(xs,ys)]
        if not spots: continue
        best=[]; q=Z/C
        big=gray(p,Z)
        for x,y in spots:      # exact match only in a small window around each coarse hit
            x0,y0=max(0,int(x*q)-36),max(0,int(y*q)-36); w=big[y0:y0+72,x0:x0+72]
            for t in TS:
                if w.shape[0]<=t.shape[0] or w.shape[1]<=t.shape[0]: continue
                c=corr(w,t); j=np.unravel_index(c.argmax(),c.shape); h=t.shape[0]/2
                if c[j]>TH: best.append((float(c[j]),x0+j[1]+h,y0+j[0]+h))
        best.sort(reverse=True); keep=[]
        for b in best:
            if all(abs(b[1]-k[1])+abs(b[2]-k[2])>24 for k in keep): keep.append(b)
        if keep: res[f'{s}-{i+1}']=[[float(round(b[1]/Z,1)),float(round(b[2]/Z,1)),float(round(b[0],2))] for b in sorted(keep,key=lambda b:(b[2],b[1]))]
    return res
if __name__=='__main__':
    # find_new_marks.py K N : do every N-th block of 20 pages, starting at block K; saves .tmp/marks/K.json
    K,N=int(sys.argv[1]),int(sys.argv[2]); out={}; slow=[]; t0=time.time(); n=0
    J=[(str(f),i,i+20) for f in sorted(Path('sources/fsm-2007').glob('*.pdf')) for i in range(0,len(fitz.open(f)),20)][K::N]
    Path('.tmp/marks').mkdir(exist_ok=True)
    for a in J:
        t=time.time(); out.update(job(a)); n+=1
        if time.time()-t>6: slow.append((Path(a[0]).stem,a[1]+1,round(time.time()-t)))
        json.dump(dict(done=n,of=len(J),marks=out),open(f'.tmp/marks/{K}.json','w'))
        if time.time()-t0>75: break
    print(K,'blocks',n,'of',len(J),'pages with marks',len(out),'s',round(time.time()-t0),'slow',slow)
