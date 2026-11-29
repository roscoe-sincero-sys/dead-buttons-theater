"""Illustrate the release console, server names, and rename dialogue."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2b3540'
DARK='#2b3540'
PAPER='#f2e5ce'
CREAM='#fff6e5'
WALNUT='#795143'
RUST='#a44936'
AMBER='#ecc584'
BLUE='#37688e'
TEAL='#3d6853'
MINT='#dce8da'
SALMON='#f0aa8d'
GOLD='#f0c77e'
GRAY='#565a55'
RULE='#c7b99f'
CAST_COLORS={'Brain':SALMON, 'Pinky':'#a3d8d4', 'Harry':GOLD, 'Kumar':'#c9dcb1'}

SERVERS=(('prod1','SRV-104','1','Digit one'),
         ('prodl','SRV-247','l','Lowercase L'),
         ('prodI','SRV-298','I','Capital I'))


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,title,subtitle):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,'Release Console',17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e6d9c7',12)
    s.text(29,67,title,38,INK,'serif')
    s.text(32,121,subtitle,17,GRAY)


def action(s,x,y,w,label,enabled):
    s.rect(x,y,w,39,BLUE if enabled else '#ded7c9',None if enabled else '#beb6a9',1,5)
    if not enabled:
        padlock(s,x+13,y+12,GRAY)
    s.text(x+w/2+(0 if enabled else 8),y+10,label,17,CREAM if enabled else GRAY,'bold','mt')


@lru_cache(maxsize=3)
def targets_plate(mode):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Choose deployment target','Payments fix')
    selected=mode=='selected'
    show_creator=mode=='creator'
    s.label(40,176,'SERVER NAME',WALNUT,12)
    s.label(360,176,'SERVER ID',WALNUT,12)
    if show_creator:
        s.label(580,176,'CREATED BY',WALNUT,12)
    for i,(name,identifier,_,_) in enumerate(SERVERS):
        y=203+i*61
        active=selected and i==1
        s.rect(28,y,795,52,MINT if active else CREAM,TEAL if active else RULE,1,6)
        s.ell(46,y+18,16,16,None,TEAL if active else GRAY,1.5)
        if active:
            s.ell(50,y+22,8,8,TEAL)
        s.text(76,y+15,name,22,INK,'mono')
        s.text(360,y+18,identifier,16,GRAY,'mono')
        if show_creator:
            s.text(579,y+17,'Brain',17,WALNUT,'bold')
        if active:
            s.text(579,y+18,'Public payments site',17,TEAL,'bold')
    action(s,680,424,143,'Deploy',selected)
    s.text(30,436,'Target selected' if selected else 'Select a server to deploy.',17,TEAL if selected else GRAY)
    return im


def targets(t,b,events):
    selected=t>=events['select']
    mode='selected' if selected else 'creator' if b['key'] in {'created','public'} else 'initial'
    return targets_plate(mode)


def letters(t,beat):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Server names','Last character of each name')
    for i,(name,identifier,last,meaning) in enumerate(SERVERS):
        x=29+i*273
        heard=i==0 or t>=beat['captions'][i][0]
        s.rect(x,170,246,292,CREAM,RULE,1,8)
        s.label(x+19,189,identifier,WALNUT,12)
        s.text(x+18,228,'prod',37,INK,'mono')
        s.rect(x+113,211,76,76,AMBER if heard else '#eee3ce',RULE,1,5)
        s.text(x+151,223,last,51,RUST if heard else GRAY,'monob','mt')
        rule(s,x+18,316,212)
        if heard:
            s.text(x+18,343,meaning,21,INK,'bold')
        s.text(x+18,405,name,21,GRAY,'mono')
    return im


def history(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Deployment history','Public payments site')
    s.rect(29,160,793,304,CREAM,RULE,1,8)
    s.label(51,184,'LAST PUBLIC DEPLOYMENT',WALNUT,12)
    s.text(51,225,'Target server',29,INK,'serif')
    s.text(51,270,'SRV-247',30,INK,'monob')
    rule(s,50,324,751)
    s.text(51,349,'Original server name',17,GRAY)
    s.text(51,390,'prod',27,INK,'mono')
    s.rect(117,379,39,44,AMBER,RULE,1,4)
    s.text(137,387,'l',28,RUST,'monob','mt')
    s.label(176,393,'LOWERCASE L',RUST,12)
    event=events['select']
    if t<event:
        action(s,591,372,190,'Select target',True)
    if event-.28<=t<event:
        f=ease((t-event+.28)/.28)
        cursor(s,506+176*f,421-29*f,.8)
    if t>=event:
        s.rect(591,365,190,52,MINT,r=6)
        s.text(686,380,'Target selected',18,TEAL,'bold','mt')
    return im


def rename(t,b,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    key=b['key']
    window(s,'Rename deployment target','Selected server · SRV-247')
    s.rect(28,161,488,306,CREAM,RULE,1,8)
    s.label(48,186,'DISPLAY NAME',WALNUT,12)
    full='Production One'
    entered=max(0,min(len(full),int((t-events['rename'])*44)))
    duplicate=entered==len(full)
    s.rect(48,224,448,51,CREAM,RUST if duplicate else RULE,1.4,5)
    value=full[:entered]
    s.text(61,239,value,23,INK)
    if duplicate:
        s.text(48,298,'A server already uses this name.',17,RUST,'bold')
    if key in {'add','tag'}:
        x=61+s.tw(value,23)+4
        s.line([(x,232),(x,264)],BLUE,2)
    rule(s,48,351,448)
    action(s,48,387,163,'Save Name',False)

    s.rect(539,161,284,306,'#eddfc4',RULE,1,8)
    s.label(559,187,'EXISTING DISPLAY NAMES',WALNUT,12)
    s.text(558,226,'Production One',23,INK,'bold')
    s.label(559,259,'SRV-104',GRAY,12)
    rule(s,559,302,243)
    s.text(558,328,'Production Two',23,INK,'bold')
    s.label(559,361,'SRV-298',GRAY,12)
    return im


TITLE_BG=grain(1280,720,'#efe0c5',2501,1.6)


def card(s,x,y,w,label,last,color):
    s.rect(x+8,y+10,w,101,'#644538',r=7)
    s.rect(x,y,w,101,CREAM,INK,1.4,7)
    s.text(x+19,y+24,label,29,INK,'mono')
    s.rect(x+w-86,y+13,66,75,color,RULE,1,5)
    s.text(x+w-53,y+26,last,40,RUST,'monob','mt')


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(727,0),(1280,0),(1280,720),(683,720)],WALNUT)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,553)
    s.text(56,234,'Prod',106,INK,'serif')
    s.text(55,350,'One.',112,RUST,'italic')
    rule(s,62,584,550)
    s.label(63,614,'EPISODE 25',WALNUT,16)
    for i,(_,identifier,last,_) in enumerate(SERVERS):
        off=36*(1-ease((t-.12-.15*i)/.77))
        card(s,777+22*i+off,170+111*i,344,identifier,last,AMBER if i==1 else '#e7d5b4')
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(747,0),(1280,0),(1280,720),(703,720)],WALNUT)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(56,219,'Prod',100,INK,'serif')
    s.text(55,329,'One.',105,RUST,'italic')
    rule(s,64,501,596)
    s.label(65,529,'EPISODE 25',WALNUT,16)

    s.rect(778,136,430,443,'#64463a',r=8)
    a=s.at(766,125)
    a.rect(0,0,430,443,CREAM,RULE,1.2,8)
    a.label(22,26,'DISPLAY NAME',WALNUT,15)
    for i,(_,_,last,_) in enumerate(SERVERS):
        y=71+i*76
        a.rect(21,y,387,62,'#f0e1c6',RULE,1,5)
        a.text(36,y+19,'Production One',23,INK,'mono')
        a.rect(347,y+10,43,43,AMBER,RULE,1,4)
        a.text(369,y+17,last,27,RUST,'monob','mt')
    if t>=stamp:
        y=335-4*(1-ease((t-stamp)/.18))
        a.rect(22,y,384,52,None,RUST,2.4,4)
        a.track(74,y+17,'RENAME PENDING',19,RUST,'monob',2)
    return s.im
