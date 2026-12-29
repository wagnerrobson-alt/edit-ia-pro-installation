import numpy as np, sys
from PIL import Image, ImageFilter
def duo(name):
    im=Image.open(f"{name}_cut.png").convert("RGBA"); a=np.array(im).astype(float)/255
    g=0.3*a[...,0]+0.59*a[...,1]+0.11*a[...,2]; m=a[...,3]>0.5
    lo,hi=np.percentile(g[m],3),np.percentile(g[m],99); g=np.clip((g-lo)/(hi-lo),0,1)**0.9
    stops=np.array([[11,11,11],[120,25,0],[255,90,0],[255,180,110],[255,240,225]])/255; xs=np.linspace(0,1,len(stops))
    out=np.stack([np.interp(g,xs,stops[:,c]) for c in range(3)]+[a[...,3]],-1)
    img=Image.fromarray((out*255).astype(np.uint8)); img=img.crop(img.getbbox()); img.save(f"{name}_duo.png"); print(name,img.size)
for n in sys.argv[1:]: duo(n)
rng=np.random.default_rng(3); H,W=1920,1080; t=np.zeros((H,W))
for s,amp in [(6,1),(12,.5),(24,.25),(48,.12)]:
    n=rng.random((s*2,int(s*2*W/H)+2))
    t+=amp*np.array(Image.fromarray((n*255).astype(np.uint8)).resize((W,H),Image.BICUBIC))/255
t=(t-t.min())/(t.max()-t.min()); yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.45)/H)**2)
v=np.clip(t**2.2*1.3*(1-r*1.4),0,1)
Image.fromarray(np.stack([v*255,v*80,v*10],-1).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)).save("tex.jpg",quality=90)
