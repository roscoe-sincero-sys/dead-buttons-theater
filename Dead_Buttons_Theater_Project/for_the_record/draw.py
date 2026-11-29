from functools import lru_cache
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

S=1.5
SIZE=(1920,1080)
INK='#142d29'; INK2='#23413a'; LINE='#415b52'; PAPER='#f7e9cb'; CREAM='#fff2d8'; HUSH='#b1c8b5'; TEAL='#286957'; CORAL='#e99064'; GOLD='#e8bb67'; DEEP='#26372e'
PEOPLE={'Brain':'#f4a07c','Pinky':'#93d2c7','Harry':'#f2c167','Kumar':'#b8d5a6'}
URW=Path(__file__).resolve().parent.parent / 'fonts'
FACES={'sans':URW/'NimbusSans-Regular.otf','bold':URW/'NimbusSans-Bold.otf','narrow':URW/'NimbusSansNarrow-Bold.otf', 'book':URW/'P052-Roman.otf','serif':URW/'P052-Bold.otf','italic':URW/'P052-BoldItalic.otf','mono':URW/'LiberationMono-Regular.ttf','monob':URW/'LiberationMono-Bold.ttf'}
@lru_cache(maxsize=200)
def face(style,size):return ImageFont.truetype(str(FACES[style]),size)

def px(v):return round(v*S)
def ease(v):
    x=min(1,max(0,v));return x*x*(3-2*x)

class Surface:
    def __init__(self,im,x=0,y=0,scale=1):self.im=im;self.d=ImageDraw.Draw(im);self.x=x;self.y=y;self.scale=scale
    def at(self,x,y,scale=1):return Surface(self.im,self.x+x*self.scale,self.y+y*self.scale,self.scale*scale)
    def p(self,x,y):return (px(self.x+x*self.scale),px(self.y+y*self.scale))
    def width(self,v):return max(1,px(v*self.scale))
    def rect(self,x,y,w,h,fill=None,out=None,lw=1,r=0):
        x0,y0=self.p(x,y);x1,y1=self.p(x+w,y+h);box=(x0,y0,x1-1,y1-1)
        if r:self.d.rounded_rectangle(box,radius=self.width(r),fill=fill,outline=out,width=self.width(lw))
        else:self.d.rectangle(box,fill=fill,outline=out,width=self.width(lw))
    def ell(self,x,y,w,h,fill=None,out=None,lw=1):self.d.ellipse((*self.p(x,y),*self.p(x+w,y+h)),fill=fill,outline=out,width=self.width(lw))
    def line(self,points,color,lw=1):self.d.line([self.p(x,y) for x,y in points],fill=color,width=self.width(lw),joint='curve')
    def poly(self,points,fill,out=None,lw=1):
        pp=[self.p(x,y) for x,y in points];self.d.polygon(pp,fill=fill)
        if out:self.d.line([*pp,pp[0]],fill=out,width=self.width(lw),joint='curve')
    def arc(self,x,y,w,h,start,stop,color,lw=1):self.d.arc((*self.p(x,y),*self.p(x+w,y+h)),start,stop,fill=color,width=self.width(lw))
    def text(self,x,y,string,size=20,color=CREAM,style='sans',anchor='lt'):
        self.d.text(self.p(x,y),string,font=face(style,self.width(size)),fill=color,anchor=anchor,stroke_width=0)
    def tw(self,string,size,style='sans'):return self.d.textlength(string,font=face(style,self.width(size)))/(S*self.scale)
    def label(self,x,y,string,color=HUSH,size=12):self.text(x,y,string,size,color,'monob')
    def track(self,x,y,string,size,color,style='monob',tracking=2):
        for c in string:self.text(x,y,c,size,color,style);x+=self.tw(c,size,style)+tracking
    def asset(self,image,x,y):self.im.paste(image,self.p(x,y))

def grain(w,h,hexcolor,seed=1,depth=1.8):
    color=np.array([int(hexcolor[i:i+2],16) for i in (1,3,5)],dtype='f');rng=np.random.default_rng(seed)
    noise=rng.standard_normal((px(h),px(w),1)).astype('f')*depth
    return Image.fromarray(np.uint8(np.clip(color[None,None,:]+noise,0,255)))

def cover(pic,w,h,center=(.5,.5),zoom=1):
    ratio=w/h;sw=min(pic.width,pic.height*ratio)/zoom;sh=sw/ratio
    left=max(0,min(pic.width-sw,center[0]*pic.width-sw/2));top=max(0,min(pic.height-sh,center[1]*pic.height-sh/2))
    return pic.resize((px(w),px(h)),Image.Resampling.BICUBIC,box=(left,top,left+sw,top+sh))

def cursor(s,x,y,scale=1):
    c=s.at(x,y,scale);pts=[(0,0),(2,23),(7.8,16.8),(12.8,26),(17.1,23.8),(12.5,14.5),(21.8,13.8)]
    c.poly([(a+1.3,b+1.7) for a,b in pts],'#7a8178');c.poly(pts,'#fffbec','#263932',1.5)

def padlock(s,x,y,color):
    s.arc(x+3,y,8.5,11,181,359,color,1.6);s.rect(x+1.5,y+5.1,11.2,8.4,color,r=1.6)

def controls(s):
    # A discreet call toolbar in the header keeps captions and faces unobstructed.
    for x in (1075,1119):s.rect(x,18,36,32,'#29443c',r=15)
    s.rect(1166,18,77,32,'#864739',r=15)
    c=s.at(1085,25);c.rect(5,1,6,10,None,CREAM,1.45,3);c.arc(2,4,12,10,0,180,CREAM,1.5);c.line([(8,13),(8,17),(4,17),(12,17)],CREAM,1.3)
    c=s.at(1126,26);c.rect(2,1,13,11,None,CREAM,1.4,2);c.poly([(15,5),(21,2),(21,12),(15,8)],None,CREAM,1.3)
    c=s.at(1191,26);c.arc(0,4,26,17,210,330,CREAM,3);c.line([(2,9),(3,12),(7,11)],CREAM,2.4);c.line([(18,11),(23,12),(24,8)],CREAM,2.4)
