"""Limited-animation puppets for the four webcam feeds, using source-art coordinates."""
from functools import lru_cache
import math
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image
from story import ROOT, CAST

SHEET = Image.open(ROOT/'Vintage Office Webcam Quartet.png').convert('RGB')
DESK = Image.open(ROOT/'Classic wired mouse on sunlit teal desk.png').convert('RGB')
# Source-sheet points run along the ink line between the lips and the eye corners.
LANDMARKS = {
 'Brain':((0,0), [(399,269.4),(411,270.8),(425,271.4),(440,267.5),(451,262.5)], [(374,202,401,207,5.4),(434,196,459,188,4.6)],(410,166)),
 'Pinky':((768,0), [(1137,230),(1148,232.7),(1165,236.5),(1185,240.8),(1199,238.5)],[(1139,157,1169,166,7.7),(1197,173,1230,180,6.6)],(1184,155)),
 'Harry':((0,512), [(359,714.8),(373,721.3),(392,727.8),(410,731),(431,733.7)],[(357,642,394,649,7.3),(431,662,467,669,6.7)],(406,655)),
 'Kumar':((768,512),[(1181.6,721.8),(1192,717.3),(1207,711.9),(1220,707.7),(1233.2,702.5)],[(1139,665,1173,652,7.2),(1200,644,1229,630,7.0)],(1174,635))}

def sample(a, ys, xs):
    return np.stack([map_coordinates(a[:,:,j], [ys,xs], order=1, mode='nearest') for j in range(3)],axis=2)

def puppet(name, level, blink):
    (ox,oy),mouth,eyes,head=LANDMARKS[name]
    im=SHEET.crop((ox,oy,ox+768,oy+512)); a=np.asarray(im).copy()
    if not (level or blink):return im
    # Pixel-space rig works locally so the original ink, lip and chin move together.
    if level:
        points=[(x-ox,y-oy) for x,y in mouth]; x0=min(x for x,y in points); x1=max(x for x,y in points)
        lx=int(x0)-4; rx=int(x1)+5; ty=math.floor(min(y for x,y in points))-20; by=math.ceil(max(y for x,y in points))+48
        patch=a[ty:by,lx:rx].astype('f');yy,xx=np.mgrid[0:patch.shape[0],0:patch.shape[1]].astype('f')
        gx=xx+lx; gy=yy+ty; lip=np.interp(gx,*zip(*points));u=np.clip((gx-x0)/(x1-x0),0,1)
        shape=np.maximum(np.sin(np.pi*u),0.)**.72
        gape=[0,2.5,4.7,7.1,10.1,13][level]*shape
        high=lip-.19*gape;low=lip+.81*gape
        dy=np.where(gy<high, .19*gape*np.exp(-((gy-high)/12)**2), -.81*gape*np.exp(-((gy-low)/22)**2))
        moved=sample(patch, yy+dy,xx); opening=np.clip(np.minimum(gy-high,low-gy)+.45,0,1)[:,:,None]
        along=(gy-high)/np.maximum(.1,gape); shade=np.full_like(moved,[76,33,29]);
        tooth=(level>1)&(along<.24)&(shape>.37);shade[tooth]=[225,188,144]
        tongue=(along>.73)&(shape>.35);shade[tongue]=[147,68,52]
        a[ty:by,lx:rx]=np.clip(moved*(1-opening)+shade*opening,0,255).astype('uint8')
    if blink:
        close=[0,.47,.93][blink]
        for x0,y0,x1,y1,h in eyes:
            x0-=ox;x1-=ox;y0-=oy;y1-=oy
            lx=int(x0)-3;rx=int(x1)+4;ty=int(min(y0,y1)-h-4);by=int(max(y0,y1)+h+6)
            patch=a[ty:by,lx:rx].astype('f');yy,xx=np.mgrid[0:patch.shape[0],0:patch.shape[1]].astype('f');gx=xx+lx;gy=yy+ty
            u=np.clip((gx-x0)/(x1-x0),0,1);shape=np.maximum(np.sin(np.pi*u),0.)**.7
            center=y0+(y1-y0)*u;top=center-h*shape;bottom=center+h*.9*shape;lid=top+(bottom-top)*close
            inside=np.clip(np.minimum.reduce([gy-top,bottom-gy,gx-x0,x1-gx])+.55,0,1)[:,:,None]
            # Stretch the upper lid and compress the visible iris towards the lower lid.
            iris_y=top+(gy-lid)/max(.07,1-close); skin_y=top-2.5-1.2*np.clip((lid-gy)/np.maximum(lid-top,.1),0,1)
            moved=sample(patch,np.where(gy<lid,skin_y,iris_y)-ty,xx)
            edge=(np.clip(1.25-abs(lid-gy),0,.76)*shape)[:,:,None]
            moved=moved*(1-edge)+np.array([64,37,26])*edge
            a[ty:by,lx:rx]=np.clip(patch*(1-inside)+moved*inside,0,255).astype('uint8')
    return Image.fromarray(a)

@lru_cache(maxsize=76)
def pose(name, level, blink):
    return puppet(name,level,blink)

# Static feed crops are cached because the illustrated animation is held on twos.
@lru_cache(maxsize=85)
def tile_image(name,w,h,level,blink,framing):
    source=pose(name,level,blink); idx=CAST.index(name)
    # Deliberate shot sizes. Wider tiles protect the eyes, foreheads and expressions.
    ratio=w/h; margin=1.0 if framing=='wide' else 1.10 if framing=='medium' else 1.23
    sw=min(766,510*ratio)/margin;sh=sw/ratio
    cx=[410,394,398,407][idx];cy=223 if sh<330 else 252
    if framing=='close':cy-=13
    left=max(1,min(767-sw,cx-sw/2)); top=max(1,min(511-sh,cy-sh/2))
    return source.resize((w,h),Image.Resampling.BICUBIC,box=(left,top,left+sw,top+sh))
