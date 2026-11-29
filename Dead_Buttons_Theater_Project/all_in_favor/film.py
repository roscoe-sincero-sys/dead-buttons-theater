"""Render the third Dead Buttons short from its voice track and original animation."""
from bisect import bisect_right
from functools import lru_cache
from pathlib import Path
import argparse, json, math, subprocess
import numpy as np
from PIL import Image, ImageDraw
from story import ROOT, CAST
from artwork import Surface, px, ease, SIZE, face, tickmark, opener, ended, NAVY, DARK, STEEL, PALE, WHITE, RED, SALMON, GREEN, MINT, GOLD, RULE, COLORS
from cast_film import pose, LANDMARKS
from meeting import PANEL, shared, risks, motion_card, poll_panel, match

TIMES=json.loads((ROOT/'timing.json').read_text());BEATS=TIMES['beats'];STARTS=[b['start'] for b in BEATS];BY_KEY={b['key']: b for b in BEATS};CLICKS={key:time for time,key in TIMES['clicks']};VOTES=TIMES['votes'];CLOSE=TIMES['close'];FPS=TIMES['fps'];AMP=np.load(ROOT/'energy.npy')

@lru_cache(maxsize=22)
def head_mesh(name,angle):
    # Localized pivot moves hair and jaw while leaving shelves and shoulders steady.
    (ox,oy),mouth,eyes,(cx,cy)=LANDMARKS[name];cx-=ox;cy-=oy;cy+=27
    def inverse(x,y):
        distance=((x-cx)/128.)**2+((y-cy)/162.)**2
        strength=math.exp(-distance*1.7); rad=math.radians(angle*2.5)*strength
        return (x+(y-cy)*rad, y-(x-cx)*rad-1.8*angle*strength)
    out=[]
    for y in range(0,512,32):
        for x in range(0,768,48):
            r=x+48;b=y+32;quad=(*inverse(x,y),*inverse(x,b),*inverse(r,b),*inverse(r,y));out.append(((x,y,r,b),quad))
    return out

@lru_cache(maxsize=66)
def acted(name,mouth,blink,attitude):
    img=pose(name,mouth,blink)
    if attitude:img=img.transform(img.size,Image.Transform.MESH,head_mesh(name,attitude),Image.Resampling.BILINEAR)
    return img

@lru_cache(maxsize=93)
def framed(name,nw,nh,mouth,blink,attitude,shot):
    picture=acted(name,mouth,blink,attitude);num=CAST.index(name);ratio=nw/nh
    zoom={'wide':1.0,'normal':1.07,'close':1.20,'tight':1.32}[shot];sw=min(764,508*ratio)/zoom;sh=sw/ratio
    cx=(410,394,401,406)[num];cy=221 if sh<326 else 249
    if shot in ('close','tight'):cy-=13
    l=max(1,min(766-sw,cx-sw/2));top=max(1,min(510-sh,cy-sh/2))
    return picture.resize((nw,nh),Image.Resampling.BICUBIC,box=(l,top,l+sw,top+sh))

def active_pose(name,b,t):
    i=CAST.index(name);active=b['person']==name;at=b['start'];key=b['key'];energy=0
    if active and at<=t<b['speech_end']:
        f=min(len(AMP)-1,2*int(t*FPS/2));energy=.70*AMP[f]+.30*AMP[max(0,f-1)]
    mouth=min(5,int(float(energy)*5.8+.30));cycle=[4.8,4.02,5.5,4.4][i];blinkt=(t+[2.7,1.6,.45,3.2][i])%cycle
    blink=2 if .05<blinkt<.125 else 1 if blinkt<.18 else 0
    attitude=0
    if active and key in ('expert','wrong','end','obvious') and name=='Brain':attitude=-1 if (t-at)>.3 else 0
    elif active and key in ('rights','first','tag') and name=='Pinky':attitude=1 if (t-at)>.29 else 0
    elif active and math.sin((t-at)*3.25+i)>.66 and energy>.18:attitude=1 if i%2 else -1
    elif not active and t>=BY_KEY['obvious']['start'] and name in ('Harry','Kumar'):attitude=1 if i==2 else -1
    return mouth,blink,attitude,float(energy)

def feed(s,box,name,b,t,shot='normal',ballot=False):
    x,y,w,h=box;mouth,blink,att,energy=active_pose(name,b,t);active=b['person']==name
    s.asset(framed(name,px(w),px(h),mouth,blink,att,shot),x,y)
    s.rect(x,y,w,h,None,COLORS[name] if active else '#718087',2.7 if active else 1)
    # Stream labels also show when each anonymous count has a matching spoken vote.
    badge_w=s.tw(name,15,'bold')+24+(16 if active else 0);s.rect(x+9,y+h-33,badge_w,25,DARK,r=4);s.text(x+18,y+h-27,name,15,WHITE,'bold')
    if active:
        for n,m in enumerate((.6,1,.78)):
            hh=4+(3+9*energy)*m;xx=x+badge_w-6+n*3.6;yy=y+h-20;s.line([(xx,yy-hh/2),(xx,yy+hh/2)],COLORS[name],1.4)
    if ballot and t>=VOTES[name]:
        s.ell(x+w-30,y+9,20,20,'#e0edda',GREEN,1);tickmark(s,x+w-26,y+14,12,GREEN,1.8)

def gallery(s,b,t):
    for name,box in zip(CAST,((30,75,603,244),(647,75,603,244),(30,331,603,244),(647,331,603,244))):feed(s,box,name,b,t,'wide')

def side(s,b,t,featured=None):
    name=featured or b['person'];others={'Brain':('Pinky','Kumar'),'Pinky':('Brain','Harry'),'Harry':('Pinky','Kumar'),'Kumar':('Brain','Harry')}[name]
    feed(s,(895,75,355,322),name,b,t,'normal')
    for x,who in zip((895,1078),others):feed(s,(x,409,172,166),who,b,t,'normal')

def wide(s,b,t,name,others):
    feed(s,(30,75,810,500),name,b,t,'close')
    for y,who in zip((75,331),others):feed(s,(854,y,396,244),who,b,t,'normal')

def two(s,b,t,pair,close=False):
    for x,who in zip((30,647),pair):feed(s,(x,75,603,500),who,b,t,'close' if close else 'normal')

def strip(s,b,t):
    for i,who in enumerate(CAST):feed(s,(30+i*308,75,296,162),who,b,t,'normal',True)

BLANK=Image.new('RGB',SIZE,NAVY);st=Surface(BLANK)
st.line([(30,63),(1250,63)],'#4b606a',1);st.line([(30,594),(1250,594)],'#5b6971',1)
st.rect(30,16,39,32,'#ebdbb0',r=7);st.rect(38,25,15,12,NAVY,r=2);st.poly([(54,27),(62,24),(62,39),(54,34)],NAVY)
st.text(80,23,'Google Meet',22,WHITE,'bold');st.line([(218,22),(218,44)],'#69777a',1.2);st.text(237,24,'License review',20,'#cbd6cf')
# Group and call controls. These are dramatized meeting graphics.
st.ell(924,27,8,8,SALMON);st.label(943,25,'REC','#edc8a2',13)
st.ell(1091,21,8,8,None,'#dbe3da',1.5);st.arc(1085,28,19,13,180,360,'#dbe3da',1.6);st.text(1111,23,'4',15,'#dbe3da','bold')
st.rect(1165,16,83,33,'#8e4b40',r=15);st.arc(1191,24,30,21,210,330,WHITE,3.1);st.line([(1193,32),(1194,36),(1200,34)],WHITE,2.5);st.line([(1211,34),(1218,36),(1218,33)],WHITE,2.5)

def open_caption(s,b,t):
    name=b['person'];part=next((q[2] for q in b['captions'] if q[0]<=t<q[1]),None)
    if part is None and t<b['end'] and t<b['speech_end']+.58:part=b['captions'][-1][2]
    if not part:return
    color=COLORS[name];s.rect(31,621,4,36,color,r=2);s.label(48,630,name.upper(),color,16)
    s.line([(151,619),(151,673)],'#6b7778',1);available=1053;size=28;out=[];row=''
    for word in part.split():
        new=f'{row} {word}'.strip()
        if row and s.tw(new,size)>available:out.append(row);row=word
        else:row=new
    if row:out.append(row)
    start=636 if len(out)==1 else 620
    for i,ln in enumerate(out):s.text(172,start+i*34,ln,size,WHITE)

def frame(t):
    if t<STARTS[0]:return opener(t)
    if t>=BEATS[-1]['end']:return ended(t-BEATS[-1]['end'])
    b=BEATS[bisect_right(STARTS,t)-1];key=b['key'];delta=t-b['start'];im=BLANK.copy();s=Surface(im);s.text(981,24,f'{int(t)//60:02d}:{int(t)%60:02d}',16,'#d7dfd3','mono')
    if key=='monday' and delta<1.6:gallery(s,b,t)
    elif key in ('monday','trial','grey','end','rights'):
        s.asset(shared(b,t,CLICKS),30,75);side(s,b,t)
    elif key=='laptop':two(s,b,t,('Brain','Pinky'))
    elif key=='expert':wide(s,b,t,'Brain',('Pinky','Harry'))
    elif key=='poll' and delta<1.35:two(s,b,t,('Brain','Kumar'))
    elif key in ('poll','two'):
        s.asset(motion_card(),30,75);side(s,b,t)
    elif key=='risks':
        s.asset(risks(t,b),30,75);side(s,b,t)
    elif key=='choices':gallery(s,b,t)
    elif key in ('proposal','harry','kumar','waiting','pinky','tally','change','closed'):
        strip(s,b,t);s.asset(poll_panel(t,VOTES,CLOSE),30,253)
    elif key in ('wrong','first'):two(s,b,t,('Brain','Pinky'),True)
    elif key=='obvious':
        strip(s,b,t);match_start=b['captions'][1][0]-.14
        s.asset(match(t,match_start) if t>=match_start else poll_panel(t,VOTES,CLOSE),30,253)
    elif key=='tag':
        if delta<.9:
            strip(s,b,t);s.asset(match(t,BY_KEY['obvious']['captions'][1][0]-.14),30,253)
        else:two(s,b,t,('Brain','Pinky'),True)
    open_caption(s,b,t);return im

def storyboard():
    thumbs=[1,3,5.6,11.8,19.0,24.05,30.8,38.6,44.2,46.7,52.9,55.05,58.72,60.3,67,71.4,74.7,77.5]
    im=Image.new('RGB',(1080,6*221),'#26383a');d=ImageDraw.Draw(im)
    for i,t in enumerate(thumbs):
        v=frame(t);v.thumbnail((360,203),Image.Resampling.LANCZOS);x=(i%3)*360;y=(i//3)*221;im.paste(v,(x,y));d.text((x+5,y+204),f'{t:05.2f}',fill='white')
    im.save(ROOT/'storyboard.jpg',quality=88)

def encode(path):
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1920x1080','-framerate',str(FPS),'-i','pipe:0','-i',str(ROOT/'mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-threads','5','-pix_fmt','yuv420p','-c:a','aac','-b:a','144k','-ar','48000','-movflags','+faststart','-metadata','title=All in Favor? | Dead Buttons Debugging Theater, Episode 03','-metadata','comment=An original illustrated workplace comedy with English dialogue and open captions.','-shortest',str(path)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as renderer:
        for i in range(TIMES['frames']):
            renderer.stdin.write(frame(i/FPS).tobytes())
            if i%360==0:print(f'Rendered {i/FPS:.0f} seconds',flush=True)
        renderer.stdin.close()
        if renderer.wait():raise RuntimeError('Video encoder failed')
    print('Finished',path,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--proof',action='store_true');p.add_argument('--out',type=Path,default=ROOT/'Dead_Buttons_03_All_in_Favor.mp4');args=p.parse_args()
    if args.proof:storyboard()
    else:
        args.out.parent.mkdir(parents=True,exist_ok=True);encode(args.out)
