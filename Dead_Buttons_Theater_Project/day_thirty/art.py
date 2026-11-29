"""Draw the tracker calendar, its scheduled reminder, and Harry’s desk calendar."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#293944'
DARK='#293944'
PAPER='#f2e5cc'
CREAM='#fff7e7'
PETROL='#395d65'
RUST='#a74b39'
TEAL='#406757'
MINT='#dce9db'
GOLD='#efca83'
SALMON='#efa98d'
GRAY='#555b57'
RULE='#c6b79c'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a3d8d4','Harry':GOLD,'Kumar':'#c9dcb1'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,label,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,label,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e6dbc8',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,121,sub,17,GRAY)


def disabled(s,x,y,w,label):
    s.rect(x,y,w,39,'#ded8cb','#c0b8aa',1,5)
    padlock(s,x+13,y+12,GRAY)
    s.text(x+36,y+10,label,17,GRAY,'bold')


def click(s,t,at,start,target):
    f=ease((t-at+.32)/.32)
    x=start[0]+(target[0]-start[0])*f
    y=start[1]+(target[1]-start[1])*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.78)


@lru_cache(maxsize=2)
def tracker_plate(expired):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'License Tracker','License tracker','Trial account')
    s.rect(28,162,500,305,CREAM,RULE,1,8)
    s.label(48,186,'TRIAL CALENDAR',PETROL,12)
    for i,day in enumerate(range(27,32)):
        x=48+i*92
        current=day==30
        s.rect(x,224,81,83,PETROL if current else '#f3e9d5',RULE,1,5)
        s.text(x+40,239,'DAY',12,CREAM if current else GRAY,'monob','mt')
        s.text(x+40,263,str(day),28,CREAM if current else INK,'monob','mt')
    rule(s,47,336,459)
    disabled(s,48,381,174,'Open Alerts')

    s.rect(548,162,276,305,'#ebdec1',RULE,1,8)
    s.label(569,186,'LICENSE TRACKER TRIAL',PETROL,12)
    s.text(569,224,'30 days',42,INK,'serif')
    rule(s,569,294,234)
    s.rect(569,325,207,42,'#f0d6c2' if expired else CREAM,r=6)
    s.text(583,337,'Trial expired' if expired else 'Day 30 of 30',20,RUST if expired else INK,'bold')
    return im


def tracker(t,b,events):
    im=tracker_plate(t>=events['open']+.23)
    if b['key'] in {'under','expired'}:
        im=im.copy()
        click(Surface(im),t,events['open'],(177,302),(117,402))
    return im


def reminders(t,b,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'License Tracker','Scheduled reminder','Tracked app · License Tracker')
    show=t>=by_key['tomorrow']['start']+.25
    for x,label,value,ink in [(28,'TRIAL ENDS','30',RUST),(432,'RENEWAL REMINDER','31',PETROL)]:
        s.rect(x,162,391,202,CREAM,RULE,1,8)
        s.label(x+19,186,label,ink,13)
        if x==28 or show:
            s.text(x+18,228,'Day',29,INK,'serif')
            s.text(x+85,212,value,58,ink,'serif')
            rule(s,x+19,296,351)
            s.text(x+19,318,'Trial expired' if x==28 else 'Scheduled',17,ink,'bold')
    disabled(s,28,403,181,'Edit Reminder')
    if b['key'] in {'yesterday','still'}:
        s.text(248,414,'Renewal reminder remains on day 31.',18,RUST,'bold')
    if b['key'] in {'move','edit'}:
        click(s,t,events['edit'],(161,340),(127,423))
    return im


def paper_sheet(s,x,y,progress):
    s.rect(x+7,y+9,521,289,'#cfbfa1',r=4)
    s.rect(x,y,521,289,CREAM,RULE,1.3,4)
    s.rect(x+1,y+1,519,52,'#d4a67d',r=4)
    s.text(x+16,y+14,'Renewals',25,INK,'serif')
    s.ell(x+427,y+19,13,13,'#745646')
    s.ell(x+479,y+19,13,13,'#745646')
    for row in range(3):
        for col in range(7):
            dx=x+17+col*69
            dy=y+67+row*42
            s.rect(dx,dy,69,42,CREAM,RULE,1)
            s.text(dx+8,dy+8,str(11+row*7+col),13,GRAY,'mono')
    rule(s,x+17,y+210,486)
    note='Renew license tracker'
    count=min(len(note),int(progress*len(note)))
    s.text(x+17,y+230,note[:count],24,RUST,'italic')


def notebook(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s desk','Renewal calendar','Harry’s note')
    elapsed=t-events['pencil']
    progress=ease(elapsed/.44)
    paper_sheet(s,112,162,progress)
    if 0<=elapsed<.50:
        x=131+204*progress
        y=410
        s.poly([(x,y),(x+9,y-9),(x+132,y-46),(x+142,y-24),(x+17,y-1)],'#d6a453',INK,1.2)
        s.poly([(x,y),(x+9,y-9),(x+17,y-1)],INK)
    return im


TITLE_BG=grain(1280,720,'#efdfc3',3001,1.6)


def day_card(s,x,y,day,caption,ink):
    s.rect(x+8,y+11,347,145,'#2d4a51',r=7)
    s.rect(x,y,347,145,CREAM,INK,1.5,7)
    s.label(x+20,y+21,caption,ink,14)
    s.text(x+18,y+57,'Day',32,INK,'serif')
    s.text(x+87,y+47,str(day),63,ink,'serif')


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(731,0),(1280,0),(1280,720),(681,720)],PETROL)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,554)
    s.text(56,227,'Day',108,INK,'serif')
    s.text(55,345,'Thirty.',111,RUST,'italic')
    rule(s,62,585,550)
    s.label(63,614,'EPISODE 30',PETROL,16)
    day_card(s,768,167,30,'TRIAL ENDS',RUST)
    shift=29*(1-ease((t-.17)/.83))
    day_card(s,816+shift,339,31,'RENEWAL REMINDER',PETROL)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(751,0),(1280,0),(1280,720),(703,720)],PETROL)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(56,217,'Day',103,INK,'serif')
    s.text(55,331,'Thirty.',105,RUST,'italic')
    rule(s,63,499,599)
    s.label(64,526,'EPISODE 30',PETROL,16)

    s.rect(776,148,441,416,'#2d4b53',r=8)
    a=s.at(764,136)
    a.rect(0,0,441,416,CREAM,RULE,1.2,8)
    a.label(24,24,'HARRY’S CALENDAR',PETROL,15)
    paper_sheet(a.at(24,68,.74),0,0,1)
    if t>=stamp:
        y=320-4*(1-ease((t-stamp)/.18))
        a.rect(24,y,392,52,None,RUST,2.4,4)
        a.track(129,y+16,'WRITTEN DOWN',20,RUST,'monob',1.8)
    return s.im
