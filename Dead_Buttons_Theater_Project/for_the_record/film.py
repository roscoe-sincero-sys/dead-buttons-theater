"""Render the edited episode from its recorded dialogue and illustrated cast."""
from bisect import bisect_right
from functools import lru_cache
from pathlib import Path
import argparse, json, math, subprocess
import numpy as np
from PIL import Image
from story import ROOT, CAST
from cast import DESK, tile_image
from draw import *
from screens import desktop, clock_window, chat_card, rings, notes_base, floppy, SW,SH,SX,SY

T=json.loads((ROOT/'timing.json').read_text()); B=T['beats']; starts=[b['start'] for b in B]; beatmap={b['key']:b for b in B}; impacts={k:time for time,k in T['clicks']};energy=np.load(ROOT/'energy.npy');FPS=T['fps']
NAMES=list(CAST); rail_x=890;rail_w=358
blank=Image.new('RGB',SIZE,INK); base=Surface(blank)
base.line([(32,65),(1248,65)],'#415a4c',1)
base.line([(32,596),(1248,596)],'#5a6a50',1)
# Small camera mark, meeting title and call controls in one restrained header.
base.rect(32,17,40,33,'#d4dab2',r=8);base.rect(41,26,15,12,'#2a5647',r=2);base.poly([(57,29),(64,26),(64,38),(57,34)],'#2a5647')
base.text(84,23,'Google Meet',23,'#f1ebd1','bold');base.line([(228,21),(228,46)],'#6a7c68',1);base.text(247,25,'License review',21,'#c3d1bb','sans')
base.ell(900,30,7,7,CORAL);base.label(918,27,'REC','#e8cfa6',12);controls(base)
base.line([(151,624),(151,670)],'#647561',1)

def pill(s,x,y,name,active,en):
    width=s.tw(name,16,'bold')+25+(20 if active else 0)
    s.rect(x,y,width,28,'#1c302a',r=6)
    s.text(x+10,y+7,name,16,CREAM,'bold')
    if active:
        center=x+width-18
        for i,k in enumerate([.63,1,.76]):
            high=4+(10*en+3)*k;s.line([(center+i*3.8,y+14-high/2),(center+i*3.8,y+14+high/2)],PEOPLE[name],1.7)

def speaking_level(time,person,b):
    if b['person']!=person or not b['start']<=time<b['speech_end']:return 0,0.
    fr=round(time*FPS);idx=min(len(energy)-1,(fr//2)*2)
    value=(energy[idx]*.76+energy[max(0,idx-1)]*.24)
    return min(5,int(np.clip(value*5.8,0,5)+.33)),float(value)

def portrait(s,box,name,b,t,framing='wide'):
    x,y,w,h=box;ii=CAST.index(name);active=name==b['person'];level,en=speaking_level(t,name,b)
    # Staggered blinks and short held drawing poses, as in limited animation.
    cycle=[4.73,3.89,5.31,4.37][ii];blinktime=(t+[1.24,2.55,.2,3.05][ii])%cycle
    blink=2 if .055<blinktime<.133 else 1 if blinktime<.19 else 0
    p=tile_image(name,px(w),px(h),level,blink,framing);s.asset(p,x,y)
    s.rect(x,y,w,h,None,PEOPLE[name] if active else '#637160',2.65 if active else 1.15)
    pill(s,x+10,y+h-37,name,active,en)

def side(s,top,bottom,b,t):
    portrait(s,(rail_x,SY,rail_w,244),top,b,t,'medium');portrait(s,(rail_x,SY+256,rail_w,244),bottom,b,t,'medium')

def gallery(s,b,t):
    for name,(x,y) in zip(CAST,[(32,SY),(646,SY),(32,SY+256),(646,SY+256)]):portrait(s,(x,y,602,244),name,b,t,'wide')

def focus(s,b,t,hero,others):
    portrait(s,(SX,SY,SW,SH),hero,b,t,'close');side(s,*others,b,t)

def twin(s,b,t,pair):
    for x,name in zip([32,646],pair):portrait(s,(x,SY,602,SH),name,b,t,'medium')

def label_plate(s,x,y,string):
    width=s.tw(string,12,'monob')+24;s.rect(x,y,width,24,'#25453b',r=3);s.label(x+12,y+7,string,'#edf1d9',12)

def screen(s,b,t):
    k=b['key'];mode='default'
    if k in ('expired','laptop'):mode='expired'
    if k=='dentist':mode='dentist'
    if k in ('form','owner'):mode='form'
    if k=='brainowner':mode='owner'
    s.asset(desktop(mode),SX,SY);a=s.at(SX,SY);p=ease((t-b['start'])/.72)
    if k in ('button','disabled','middle','change'):
        target,lower=clock_window(a,t,k in ('middle','change'))
        x,y=target
        if k=='button':
            x=111+(x-111)*p;y=358+(y-358)*p
        elif k=='disabled':
            frac=ease((t-b['start']-.28)/1.24);x=x+(lower[0]-x)*frac;y=y+(lower[1]-y)*frac
        elif k=='middle':
            x=x-42*(1-ease((t-b['start']-1.03)/1.17));y-=11*(1-ease((t-b['start']-1.03)/1.17))
        else:x+=2.5*math.sin(t*1.3)
        for source in ('button','disabled','middle'):
            age=t-impacts[source]
            if 0<=age<.4:rings(a,x,y,age)
        cursor(a,x,y,.91)
    elif k=='dentist':
        cursor(a,610+18*p,281+10*p,.95)
    elif k=='link':
        tx,ty=chat_card(a,t-b['start']);frac=ease((t-b['start']-.19)/1.13);x=386+(tx-386)*frac;y=366+(ty-366)*frac;rings(a,x,y,t-impacts['link'],True);cursor(a,x,y,.98)
    elif k in ('form','owner','brainowner'):cursor(a,391-54*p,370+4*p,.90)
    elif k=='expired':cursor(a,422,358,.87)
    elif k=='laptop':cursor(a,422-16*p,358,.87)
    s.rect(SX,SY,SW,SH,None,'#667c6a',1)
    if k in ('link',):side(s,'Harry','Pinky',b,t)
    elif k in ('owner',):side(s,'Kumar','Brain',b,t)
    elif k=='change':side(s,'Kumar','Pinky',b,t)
    elif k in ('brainowner','form','laptop','dentist','disabled'):side(s,'Pinky','Brain',b,t)
    else:side(s,'Brain','Pinky',b,t)

def type_text(s,x,y,txt,start,t,rate=28,size=28,color='#344439',style='book'):
    length=max(0,int((t-start)*rate));s.text(x,y,txt[:length],size,color,style)

def notebook(s,b,t):
    k=b['key'];s.asset(notes_base(k),SX,SY);a=s.at(SX,SY);st=b['start']
    if k=='heard':type_text(a,96,288,'Mouse click audible.',st+.12,t,15)
    elif k=='risks':
        for txt,delay,j in [('Logins',.52,0),('SSL certificates',1.83,1),('Scheduled jobs',3.35,2)]:
            if t>st+delay:
                yy=209+j*64;a.ell(98,yy+4,19,19,None,'#737e59',1.6);type_text(a,140,yy,txt,st+delay,t,22,27)
    else:type_text(a,96,401,'Mouse issue.',st+.47,t,13,29,'#834b3d','italic')
    if k=='risks':side(s,'Kumar','Brain',b,t)
    elif k=='heard':side(s,'Harry','Pinky',b,t)
    else:side(s,'Brain','Harry',b,t)

@lru_cache(maxsize=15)
def desk_plate(step,kind):
    zoom=1.0+.018*step;mid=(.59,.56) if kind=='mic' else (.59,.56)
    return cover(DESK,SW,SH,mid,zoom)

def macro(s,b,t):
    k=b['key'];age=t-impacts['mic'];step=5 if k=='finger' else min(7,max(0,int((t-b['start'])*2)))
    if k=='mic' and 0<age<.14:step+=2
    s.asset(desk_plate(step,k),SX,SY);a=s.at(SX,SY);label_plate(a,14,14,'PINKY’S DESK')
    if k=='mic' and 0<=age<.56:
        bump=1+.07*math.exp(-age*7);cap=a.at(43,326,bump);cap.rect(3,4,221,69,'#876844',r=3);cap.rect(0,0,221,69,'#f4dcab',r=3);cap.text(20,12,'CLICK.',55,'#873e2c','italic')
    if k=='finger' and t>b['start']+.45:
        prog=ease((t-b['start']-.45)/.22);x=369;y=267
        # Ink-print graphic on the mouse as Pinky examines the evidence.
        for j in range(6):
            if prog<.15*j:continue
            r=7+j*3.5;a.arc(x-r,y-r*.83,r*2,r*1.66,205,489,'#b48d5b',1.0)
    s.rect(SX,SY,SW,SH,None,'#667c6a',1);side(s,'Pinky','Harry',b,t)

def caption(s,b,t):
    name=b['person'];text_content=None
    for begin,end,line in b['captions']:
        if begin<=t<min(b['end'],end+.04):text_content=line;break
    # Hold short retorts long enough to read. The big click gets its own caption.
    if text_content is None and t<b['end'] and b['key'] not in ('mic','brainowner','share'):
        text_content=b['captions'][-1][2]
    if b['key']=='mic' and impacts['mic']-.02<=t<impacts['mic']+.55:name='SOUND';text_content='[loud mouse click]'
    if not text_content:return
    accent=PEOPLE.get(name,GOLD);s.rect(32,633,4,24,accent,r=2);s.label(47,640,name.upper(),accent,16)
    maxlen=1054;size=28;words=text_content.split();rows=[];row=''
    for w in words:
        test=(row+' '+w).strip()
        if row and s.tw(test,size)>maxlen:rows.append(row);row=w
        else:row=test
    if row:rows.append(row)
    y=639 if len(rows)==1 else 620
    for i,ln in enumerate(rows):s.text(176,y+i*34,ln,size,CREAM,'sans')

TITLE=grain(1280,720,'#193e34',927,1.5)
ENDCARD=grain(620,467,'#f3dfb7',345,1.8)
@lru_cache(maxsize=9)
def title_art(step):return cover(DESK,1280,720,(.56,.5),1+.004*step)

def opener(t):
    step=min(7,int(t*3.5));im=title_art(step).copy();s=Surface(im)
    # A slanted paper edge echoes the desk pencil in the original illustration.
    mask=Image.new('L',SIZE,0);md=ImageDraw.Draw(mask);md.polygon([(0,0),(px(648),0),(px(518),px(720)),(0,px(720))],fill=255);im.paste(TITLE,(0,0),mask)
    s.line([(650,0),(520,720)],'#efa66a',3);s.track(52,62,'DEAD BUTTONS',19,'#f2dcb5','monob',2.0);s.text(52,96,'Debugging Theater',29,'#c2d2b8','book');s.line([(53,148),(466,148)],'#6b8872',1)
    s.text(48,205,'For the',80,'#f6e8ca','book');s.text(45,302,'Record.',111,'#f5d9aa','italic');s.line([(52,449),(213,449)],'#db905e',4)
    s.label(52,559,'EPISODE 02','#e6b577',16);s.text(52,596,'The license renewal meeting',24,'#e6e9d2','sans');return im

def closer(t):
    im=TITLE.copy();s=Surface(im);s.track(44,50,'DEAD BUTTONS',17,'#edcc98','monob',1.8);s.text(45,77,'Debugging Theater',24,'#d2dec4','book')
    s.text(39,222,'For the',83,CREAM,'book');s.text(35,317,'Record.',110,'#efc99d','italic');s.label(45,614,'EPISODE 02','#d3aa72',15)
    s.rect(576,133,620,467,'#102d24',r=4);s.asset(ENDCARD,568,124);s.line([(605,202),(1147,202)],'#b09e72',1)
    s.label(607,161,'HARRY’S MINUTES','#6c634a',16);s.text(1147,161,'02',15,'#746a52','mono','rt')
    s.label(607,242,'MOUSE TEST','#846545',14);s.text(605,288,'Pinky’s mouse works.',44,'#30523d','serif');s.line([(606,371),(1147,371)],'#c5af80',1)
    s.label(607,410,'ACTION ITEM','#846545',14);type_text(s,607,449,'Brain to sign the renewal.',.40,t,30,28,'#3a4735','book')
    return im

def frame(i):
    t=i/FPS
    if t<B[0]['start']:return opener(t)
    if t>=B[-1]['end']:return closer(t-B[-1]['end'])
    b=B[bisect_right(starts,t)-1];k=b['key'];im=blank.copy();s=Surface(im);s.text(956,26,f'{int(t)//60:02}:{int(t)%60:02}',16,'#d1d9c3','mono')
    if k=='minutes':gallery(s,b,t)
    elif k=='shareware':s.asset(floppy(),SX,SY);side(s,'Brain','Pinky',b,t)
    elif k in ('heard','risks','mouseissue'):notebook(s,b,t)
    elif k=='expert':focus(s,b,t,'Brain',('Pinky','Harry'))
    elif k=='server':focus(s,b,t,'Brain',('Kumar','Pinky'))
    elif k=='mic' and t<b['start']+1.30:focus(s,b,t,'Pinky',('Brain','Harry'))
    elif k in ('mic','finger'):macro(s,b,t)
    elif k in ('where','share'):twin(s,b,t,('Brain','Pinky'))
    else:screen(s,b,t)
    caption(s,b,t);return im

def proof():
    # The contact sheet shows every type of cut before the final encode.
    shots=[('title',1),('gallery',3.3),('expired',7.4),('trial',14.3),('dentist',18.7),('clock',24.3),('Brain',29.6),('center',33.4),('click',39.38),('minutes',41.4),('questions',53.4),('message',58.7),('signed',66.8),('switch',69.9),('ending',73.4)]
    sheet=Image.new('RGB',(1080,5*224),'#263328');d=ImageDraw.Draw(sheet)
    for idx,(n,t) in enumerate(shots):
        im=frame(round(t*FPS));im.thumbnail((360,203),Image.Resampling.LANCZOS);x=(idx%3)*360;y=(idx//3)*224;sheet.paste(im,(x,y));d.text((x+5,y+204),f'{t:.1f}  {n}',fill='white')
    sheet.save(ROOT/'contact.jpg',quality=90)

if __name__=='__main__':
    cli=argparse.ArgumentParser();cli.add_argument('--proof',action='store_true');cli.add_argument('--out',type=Path,default=ROOT/'Dead_Buttons_02_For_the_Record.mp4');args=cli.parse_args()
    if args.proof:proof()
    else:
        args.out.parent.mkdir(exist_ok=True,parents=True)
        pipe=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1920x1080','-framerate',str(FPS),'-i','pipe:0','-i',str(ROOT/'mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast','-crf','19','-threads','5','-pix_fmt','yuv420p','-c:a','aac','-b:a','144k','-ar','48000','-movflags','+faststart','-metadata','title=For the Record | Dead Buttons Debugging Theater, Episode 02','-metadata','comment=An original illustrated workplace comedy. English dialogue and open captions.','-shortest',str(args.out)],stdin=subprocess.PIPE)
        try:
            for i in range(T['frames']):
                pipe.stdin.write(frame(i).tobytes())
                if i%240==0:print('Frames through',i//FPS,'seconds',flush=True)
        finally:pipe.stdin.close()
        if pipe.wait()!=0:raise RuntimeError('Video encoder did not finish')
        print('Finished',args.out,flush=True)
