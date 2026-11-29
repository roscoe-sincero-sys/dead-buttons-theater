"""The fictional call menu and coverage schedule shown to the team."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,pill,handset,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#59536c'
PANEL='#faf2e7'
MUTED='#6c6571'
OPTIONS=['Payments','Payment problem','Supervisor']


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.45,2);s.line([(16,25),(26,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#e7dee9','sans','rt')
    return im


def heading(s,title,note):
    s.text(28,74,title,41,INK,'serif');s.text(30,133,note,18,MUTED,'book');edge(s,31,168,790)


def arc_rings(s,x,y,t,ink=TEAL):
    if 0<=t<.54:
        s.arc(x+37,y-11,30,54,270,75,ink,2.3)
        if int(t*10)%2==0:s.arc(x+44,y-18,41,68,270,75,ink,2.0)


@lru_cache(maxsize=1)
def menu_bg():
    im=shell('Kumar','Test call');s=Surface(im)
    heading(s,'Payments line','Customer test call · Main menu')
    s.rect(30,184,487,242,'#efeadf','#c9c1b7',1.1,6)
    s.rect(537,184,285,242,'#e9e4e9','#c6b9ca',1.1,6)
    s.label(55,202,'CHOOSE A DEPARTMENT','#625569',13)
    s.label(553,202,'KEYPAD','#625569',13)
    return im


def phone(t,b,menu_beat,events):
    im=menu_bg().copy();s=Surface(im)
    first,second,third=(events[k] for k in ('one','two','three'))
    chosen=3 if t>=third else 2 if t>=second else 1 if t>=first else 0
    if b['key']=='menu':
        chosen=max(i+1 for i,cue in enumerate(menu_beat['captions']) if t>=cue[0]-.001)
    for i,label in enumerate(OPTIONS):
        y=230+i*55;active=chosen==i+1
        s.rect(50,y,441,47,'#e1e9d8' if active else '#f9f2e6','#a9bcaa' if active else '#d0c4b4',1.1,5)
        s.ell(62,y+9,28,28,TEAL if active else '#d8cebc');s.text(76,y+15,str(i+1),15,CREAM if active else INK,'bold','mt')
        s.text(105,y+13,label,20,INK,'bold' if active else 'sans')
    for i in range(9):
        x=553+(i%3)*86;y=225+(i//3)*59;highlight=(i+1==chosen and b['key']!='menu')
        s.rect(x,y,79,51,'#d7e4d1' if highlight else '#faf0e0','#a8bcab' if highlight else '#c8b8bf',1.15,5)
        s.text(x+40,y+12,str(i+1),22,TEAL if highlight else INK,'serif','mt')
    y=450
    if b['key'] in ('call','menu'):msg='Connected to the phone menu' if t>=events['dial'] or b['key']=='menu' else 'Dialing the payments line…'
    elif chosen==0:msg='Waiting for a selection'
    else:
        k=('one','two','three')[chosen-1];route='Brain' if chosen==3 else 'Pinky'
        msg=f'Option {chosen}  ·  '+(f'Ringing {route}’s desk' if t>=events['ring_'+k] else 'Connecting…')
        arc_rings(s,743,428,t-events['ring_'+k])
    s.text(32,y,msg,18,TEAL,'bold')
    return im


@lru_cache(maxsize=1)
def log_bg():
    im=shell('Kumar','Call activity');s=Surface(im)
    heading(s,'Payments line activity','Customer test call')
    return im


def record(t,b,events):
    im=log_bg().copy();s=Surface(im);visible=[]
    if t>=events['ring_one']:visible.append(('1','Payments','Pinky'))
    if t>=events['ring_two']:visible.append(('2','Payment problem','Pinky'))
    if t>=events['ring_three']:visible.append(('3','Supervisor','Brain'))
    if t>=events['ring_transfer']:visible.append(('→','Supervisor transfer','Pinky'))
    for i,(number,label,who) in enumerate(visible):
        y=187+i*66;s.rect(31,y,790,57,'#e9eddf' if i==len(visible)-1 else '#f5ecdf','#c5c5b4',1.0,5)
        s.text(59,y+18,number,23,TEAL,'narrow','mt');s.text(97,y+18,label,20,INK,'serif')
        s.text(791,y+19,who+'’s desk',18,TEAL,'bold','rt')
    if visible:
        active_no=len(visible);st=[events['ring_one'],events['ring_two'],events['ring_three'],events['ring_transfer']][active_no-1]
        if 0<=t-st<.66:handset(s,585,195+66*(active_no-1),.71,TEAL)
    return im


@lru_cache(maxsize=1)
def transfer_bg():
    im=shell('Brain','Supervisor line');s=Surface(im)
    heading(s,'Supervisor call','Payments line · Option 3')
    s.rect(32,202,788,209,'#ece7e8','#c5b8c2',1.15,6)
    return im


def transfer(t,b,events):
    im=transfer_bg().copy();s=Surface(im);at=events['transfer'];r=events['ring_transfer']
    s.ell(58,232,73,73,'#d6e1d3','#a6b8aa',1.25);handset(s,74,244,.92,TEAL)
    finished=t>=at+.16
    s.text(152,239,'Ringing Pinky' if finished else 'Connected to Brain',36,TEAL,'serif')
    s.text(153,302,'Forwarded by Brain' if finished else 'Supervisor',20,MUTED,'book')
    if finished:
        arc_rings(s,78,247,t-r,TEAL)
        s.text(780,367,'Transfer complete',17,TEAL,'bold','rt')
    else:
        s.rect(564,352,229,43,BLUE,r=6);s.text(678,365,'Transfer to Pinky',18,CREAM,'bold','mt')
        p=ease((t-at+1.10)/.96);cursor(s,531+151*p,414-37*p,.92)
    return im


SHEET=grain(W,H,'#efdfba',5514,1.68)


def coverage(t,b,schedule_beat):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#d9bb89');s.track(27,14,'HARRY’S COVERAGE SCHEDULE',14,INK,tracking=1.45)
    s.text(29,77,'Payments lunch cover',44,INK,'serif');edge(s,31,151,790)
    s.rect(31,181,790,204,'#fcf0d3','#ccb48e',1.16,6)
    s.text(51,205,'12:00 PM – 1:00 PM',29,INK,'serif');edge(s,50,260,749)
    s.label(52,290,'COVERED BY','#75614f',13)
    p=ease((t-schedule_beat['start']-.56)/1.26);phrase='Phone menu';s.text(52,321,phrase[:round(len(phrase)*p)],32,TEAL,'book')
    s.rect(579,415,240,48,'#e5e0d7','#c9beb1',1.1,5);padlock(s,596,431,'#9a8e80');s.text(706,431,'Assign a backup',17,'#8f8274','bold','mt')
    if b['key']=='tag':s.text(33,432,'Call destination: Pinky’s desk',18,RUST,'book')
    return im
