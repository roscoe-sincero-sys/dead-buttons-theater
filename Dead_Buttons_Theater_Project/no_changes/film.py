"""Assemble the illustrated footage, captions and dialogue into a 1080p short."""
import argparse
from bisect import bisect_right
from functools import lru_cache
import json
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw
from story import ROOT, CAST
from art import Surface, SIZE, px, ease, title, closing, INK, DARK, CREAM, SALMON, GOLD, TEAL, CAST_COLORS
from cast_film import pose, LANDMARKS
from props import maintenance, pay, paid, metrics, summary, W, H

TIMING = json.loads((ROOT/'timing.json').read_text())
BEATS = TIMING['beats']
STARTS = [b['start'] for b in BEATS]
BY_KEY = {b['key']: b for b in BEATS}
EVENTS = TIMING['events']
AMP = np.load(ROOT/'energy.npy')
FPS = TIMING['fps']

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
    if active and key in ('join','change','again','why') and name=='Brain':attitude=-1 if (t-at)>.3 else 0
    elif active and key in ('grey','receipt','nothing') and name=='Pinky':attitude=1 if (t-at)>.29 else 0
    elif active and math.sin((t-at)*3.25+i)>.66 and energy>.18:attitude=1 if i%2 else -1
    elif not active and BY_KEY['off']['start'] < t < BY_KEY['tag']['end'] and name in ('Harry','Kumar'):attitude=1 if i==2 else -1
    return mouth,blink,attitude,float(energy)

def feed(s,box,name,b,t,shot='normal'):
    x,y,w,h=box
    mouth,blink,attitude,en=active_pose(name,b,t)
    active=b['person']==name
    s.asset(framed(name,px(w),px(h),mouth,blink,attitude,shot),x,y)
    s.rect(x,y,w,h,None,CAST_COLORS[name] if active else '#74697b',2.65 if active else 1)
    name_width=s.tw(name,15,'bold')+21+(18 if active else 0)
    s.rect(x+9,y+h-34,name_width,26,DARK,r=5)
    s.text(x+18,y+h-27,name,15,CREAM,'bold')
    if active:
        for i,weight in enumerate((.63,1,.76)):
            hh=4+en*11*weight;cx=x+name_width-5+i*3.4;cy=y+h-21
            s.line([(cx,cy-hh/2),(cx,cy+hh/2)],CAST_COLORS[name],1.4)


def gallery(s,b,t):
    for name,(x,y) in zip(CAST,((30,75),(647,75),(30,329),(647,329))):
        feed(s,(x,y,603,244),name,b,t,'wide')


def two(s,b,t,names):
    for x,name in zip((30,647),names):
        feed(s,(x,75,603,497),name,b,t,'close')


def cutaway(s,b,t,large,other):
    feed(s,(30,75,882,497),large,b,t,'close')
    for y,name in zip((75,329),other):
        feed(s,(926,y,324,244),name,b,t,'normal')


def shared(s,b,t,art,companions=None):
    s.asset(art,30,75)
    s.rect(30,75,W,H,None,'#716476',1)
    if companions is None:
        first=b['person'] if b['person'] in CAST else 'Brain'
        second='Pinky' if first=='Brain' else 'Brain'
    else:
        first,second=companions
    feed(s,(897,75,353,244),first,b,t,'normal')
    feed(s,(897,329,353,244),second,b,t,'normal')


BACKGROUND=Image.new('RGB',SIZE,INK)
head=Surface(BACKGROUND)
head.line([(30,63),(1250,63)],'#61766a',1)
head.line([(30,594),(1250,594)],'#61766a',1)
head.rect(30,15,39,33,'#e6c798',r=6);head.rect(38,24,15,13,'#647c6d',r=2);head.poly([(54,26),(61,23),(61,39),(54,35)],'#647c6d')
head.text(80,22,'Google Meet',22,CREAM,'bold');head.line([(221,20),(221,45)],'#819c8a',1)
head.text(239,23,'Friday maintenance',20,'#e1ecdf')
head.ell(942,28,8,8,SALMON);head.label(961,26,'REC','#f1cab3',12)
head.ell(1100,21,8,8,None,'#e0d8e2',1.35);head.arc(1094,28,19,13,180,360,'#e0d8e2',1.55)
head.rect(1168,16,80,33,'#904d50',r=16);head.arc(1194,24,29,21,210,330,CREAM,3.1)
head.line([(1196,33),(1197,36),(1203,34)],CREAM,2.4);head.line([(1213,34),(1220,36),(1220,33)],CREAM,2.4)


def caption(s,b,t):
    name=b['person']
    line=next((part for start,end,part in b['captions'] if start<=t<end),None)
    if line is None and t<b['speech_end']+.46:
        line=b['captions'][-1][2]
    sounds=[('locked','[click]',.24),('single_click','[click]',.24),('receipt','[payment chime]',.33)]
    for event,word,duration in sounds:
        if EVENTS[event]<=t<EVENTS[event]+duration and t>=b['speech_end']:
            name='Sound';line=word
    if not line:return
    color=CAST_COLORS.get(name,GOLD)
    s.rect(31,628,4,30,color,r=2);s.label(47,635,name.upper(),color,16)
    s.line([(161,618),(161,672)],'#756382',1)
    size=28;out=[];row=''
    for word in line.split():
        nxt=f'{row} {word}'.strip()
        if row and s.tw(nxt,size)>1056:out.append(row);row=word
        else:row=nxt
    if row:out.append(row)
    start=637 if len(out)==1 else 618
    for i,ln in enumerate(out):s.text(184,start+i*34,ln,size,CREAM)


def room(s,b,t):
    if t>=EVENTS['join']:
        gallery(s,b,t)
        return
    x,y=30,75
    s.rect(x,y,603,244,'#374943','#6c8076',1.15)
    s.ell(268,116,120,120,'#465c50','#6d897b',1.3);s.text(327,148,'B',43,'#d8e2d3','serif','mt')
    s.text(330,257,'Brain · Out of office',20,'#d5e3d3','bold','mt')
    for who,(x,y) in zip(('Pinky','Harry','Kumar'),((647,75),(30,329),(647,329))):
        feed(s,(x,y,603,244),who,b,t,'wide')


def frame(t):
    if t<STARTS[0]:return title(t)
    if t>=BEATS[-1]['end']:
        start=BEATS[-1]['end']
        return closing(t-start,EVENTS['stamp']-start)
    b=BEATS[bisect_right(STARTS,t)-1]
    key=b['key'];im=BACKGROUND.copy();s=Surface(im)
    s.text(998,23,f'{int(t)//60:02}:{int(t)%60:02}',16,'#e3eee1','mono')
    s.text(1120,24,'4' if t>=EVENTS['join'] else '3',15,'#e1e9dc','bold')
    if key in ('nine','out','join'):room(s,b,t)
    elif key=='grey':shared(s,b,t,maintenance(t,b,EVENTS),('Pinky','Kumar'))
    elif key=='leave':two(s,b,t,('Harry','Pinky'))
    elif key in ('invoice','once','processing','receipt'):
        screen=paid(t,b,EVENTS) if t>=EVENTS['receipt'] else pay(t,b,EVENTS)
        shared(s,b,t,screen,('Kumar','Pinky') if key=='once' else ('Pinky','Kumar'))
    elif key in ('six','up'):
        shared(s,b,t,metrics(t,b),('Harry','Kumar') if key=='six' else ('Kumar','Harry'))
    elif key=='tested':shared(s,b,t,summary(t,b),('Harry','Brain'))
    elif key=='nothing':shared(s,b,t,summary(t,b),('Pinky','Brain'))
    elif key in ('change','again','why'):cutaway(s,b,t,'Brain',('Pinky','Harry'))
    elif key=='off':two(s,b,t,('Kumar','Brain'))
    else:cutaway(s,b,t,'Harry',('Pinky','Brain'))
    if EVENTS['join']<=t<EVENTS['join']+1.13:
        s.rect(986,525,250,39,'#263d36',r=5);s.ell(999,540,8,8,'#a8cfab');s.text(1020,536,'Brain joined',16,CREAM,'bold')
    caption(s,b,t)
    return im


def storyboard():
    points=[1.81,4.12,8.69,13.18,15.87,18.43,21.23,22.26,24.77,26.62,28.81,31.7,34.39,36.22,40.18,45.06,47.65,52.93,56.48,60.06]
    sheet=Image.new('RGB',(1200,5*185),'#4e6156');d=ImageDraw.Draw(sheet)
    for i,t in enumerate(points):
        still=frame(t);still.thumbnail((300,169),Image.Resampling.LANCZOS)
        x=(i%4)*300;y=(i//4)*185;sheet.paste(still,(x,y));d.text((x+5,y+170),f'{t:05.2f}',fill='white')
    sheet.save(ROOT/'storyboard.jpg',quality=92)


def render(path):
    words=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24',
           '-video_size','1920x1080','-framerate',str(FPS),'-i','pipe:0','-i',str(ROOT/'mix.wav'),
           '-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-threads','5',
           '-pix_fmt','yuv420p','-c:a','aac','-b:a','144k','-ar','48000','-movflags','+faststart',
           '-metadata','title=No Changes | Dead Buttons Debugging Theater, Episode 18',
           '-metadata','comment=Illustrated workplace comedy with open captions and English dialogue.',
           '-shortest',str(path)]
    with subprocess.Popen(words,stdin=subprocess.PIPE) as pipe:
        for i in range(TIMING['frames']):
            pipe.stdin.write(frame(i/FPS).tobytes())
            if i%(FPS*12)==0:print(f'Rendered {i/FPS:.0f} seconds',flush=True)
        pipe.stdin.close()
        if pipe.wait()!=0:raise RuntimeError('Video encoding failed')
    print('Finished',path,flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--proof',action='store_true')
    parser.add_argument('--out',type=Path,default=ROOT/'Dead_Buttons_18_No_Changes.mp4')
    args=parser.parse_args()
    if args.proof:storyboard()
    else:
        args.out.parent.mkdir(parents=True,exist_ok=True);render(args.out)
