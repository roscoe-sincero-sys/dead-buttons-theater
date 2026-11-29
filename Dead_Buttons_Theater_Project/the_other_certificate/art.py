"""Draw the browser warning, certificate path, and proxy access console."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2c3745'
DARK='#2c3745'
PAPER='#f3e6ce'
CREAM='#fff7e6'
INDIGO='#4b5870'
RUST='#a64e3b'
TEAL='#3d6856'
MINT='#dce8dc'
BLUE='#386b93'
SALMON='#eeab90'
GOLD='#f0c981'
GRAY='#555a56'
RULE='#c6b99e'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a1d7d3','Harry':GOLD,'Kumar':'#c9dcb1'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def alert(s,x,y,size):
    s.poly([(x+size*.5,y),(x+size,y+size*.88),(x,y+size*.88)],'#efd4a6',RUST,2)
    cx=x+size*.5
    s.line([(cx,y+size*.30),(cx,y+size*.57)],RUST,2.8)
    s.ell(cx-size*.042,y+size*.68,size*.084,size*.084,RUST)


def pill(s,x,y,label,good):
    ink=TEAL if good else RUST
    s.rect(x,y,s.tw(label,16,'bold')+47,33,MINT if good else '#f1dbc7',r=16)
    s.ell(x+14,y+13,7,7,ink)
    s.text(x+30,y+8,label,16,ink,'bold')


def window(s,name,title,subtitle):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,name,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e8dcc8',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,121,subtitle,17,GRAY)


def click(s,t,at,start,target):
    f=ease((t-at+.35)/.35)
    x=start[0]+(target[0]-start[0])*f
    y=start[1]+(target[1]-start[1])*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.78)


@lru_cache(maxsize=3)
def warning_plate(access,support):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,40,DARK)
    s.text(20,11,'Browser',17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e6dac7',12)
    s.rect(29,57,39,36,CREAM,RULE,1,5)
    s.arc(39,65,17,17,35,327,INDIGO,2)
    s.poly([(55,64),(58,74),(49,72)],INDIGO)
    s.rect(81,57,742,36,CREAM,RULE,1,5)
    s.text(96,68,'payments.example.test',16,GRAY,'mono')
    s.rect(28,123,514,344,CREAM,RULE,1,8)
    alert(s,48,146,48)
    s.text(48,214,'Your connection',35,INK,'serif')
    s.text(48,253,'is not private',35,INK,'serif')
    pill(s,48,318,'Certificate expired',False)

    s.rect(564,123,259,344,'#ece0c5',RULE,1,8)
    s.label(582,147,'REQUESTED PAGE',INDIGO,12)
    s.text(581,188,'Proxy access' if access else 'Public payments',24,INK,'serif')
    rule(s,582,234,221)
    if support:
        s.label(582,262,'PROXY TEAM PHONE',INDIGO,12)
        s.text(582,293,'Listed on access page',17,RUST,'bold')
    return im


def warning(t,b,events):
    access=t>=events['warn']
    key=b['key']
    im=warning_plate(access,key=='number').copy()
    s=Surface(im)
    checked='09:41:29' if access else ('09:41:08' if t>=events['refresh'] else '09:41:02')
    s.label(48,417,'CHECKED '+checked,GRAY,12)
    if key in {'refresh','did'}:
        click(s,t,events['refresh'],(121,121),(49,75))
    return im


def path(t,by_key):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Certificate review','Which certificate does the browser see?','Public payments')
    panels=((28,'Browser','Public connection'),(314,'Proxy','Public certificate'),(600,'Web server','Renewed locally'))
    for x,name,detail in panels:
        s.rect(x,176,224,211,CREAM,RULE,1,8)
        s.text(x+17,203,name,25,INK,'serif')
        s.text(x+18,241,detail,16,GRAY)
        rule(s,x+18,280,188)
    if t>=by_key['wrong']['start']:
        pill(s,618,307,'Renewed',True)
    if t>=by_key['wrong']['captions'][-1][0]-.12:
        pill(s,332,307,'Expired',False)
    for x,ink in ((258,RUST),(544,INDIGO)):
        s.line([(x,247),(x+49,247)],ink,2.8)
        s.poly([(x+49,241),(x+49,253),(x+56,247)],ink)
    s.rect(28,410,796,47,'#eadbc0',r=5)
    s.text(46,424,'The proxy presents the certificate to the browser.',18,INK,'bold')
    return im


def console(t,b,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Proxy Console','Public payments proxy','Certificate settings')
    s.rect(28,163,490,305,CREAM,RULE,1,8)
    s.label(48,187,'ACTIVE CERTIFICATE',INDIGO,12)
    pill(s,48,216,'Expired',False)
    rule(s,48,267,449)
    s.text(48,294,'Permission required to replace it.',18,GRAY)
    s.rect(48,377,218,41,'#ded8ca','#c0b7a9',1,5)
    padlock(s,61,390,GRAY)
    s.text(85,388,'Replace Certificate',17,GRAY,'bold')
    s.rect(540,163,283,305,'#ecdec4',RULE,1,8)
    s.label(560,187,'CERTIFICATE ACCESS',INDIGO,12)
    s.text(559,228,'Ask the proxy team',25,INK,'serif')
    rule(s,559,278,243)
    s.text(559,302,'Opens the access page',17,GRAY)
    s.rect(560,376,184,41,BLUE,r=5)
    s.text(652,387,'Request Access',17,CREAM,'bold','mt')
    if b['key']=='request':
        click(s,t,events['request'],(525,354),(651,398))
    return im


TITLE_BG=grain(1280,720,'#efe1c7',2901,1.58)


def certificate(s,x,y,label,state,good):
    s.rect(x+9,y+11,349,154,'#3c475e',r=6)
    s.rect(x,y,349,154,CREAM,INK,1.5,6)
    s.label(x+19,y+21,label,INDIGO,14)
    rule(s,x+19,y+57,309)
    pill(s,x+19,y+84,state,good)
    s.ell(x+267,y+76,55,55,'#e8d4aa',RULE,1.2)
    padlock(s,x+287,y+96,TEAL if good else RUST)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(732,0),(1280,0),(1280,720),(684,720)],INDIGO)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,146,557)
    s.text(57,235,'The Other',86,INK,'serif')
    s.text(55,337,'Certificate.',91,RUST,'italic')
    rule(s,62,584,551)
    s.label(63,613,'EPISODE 29',INDIGO,16)
    certificate(s,763,165,'WEB SERVER','Renewed',True)
    shift=32*(1-ease((t-.19)/.79))
    certificate(s,817+shift,348,'PUBLIC PROXY','Expired',False)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(750,0),(1280,0),(1280,720),(701,720)],INDIGO)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(56,224,'The Other',84,INK,'serif')
    s.text(55,326,'Certificate.',90,RUST,'italic')
    rule(s,63,499,600)
    s.label(64,528,'EPISODE 29',INDIGO,16)

    s.rect(778,145,436,420,'#3c465d',r=8)
    a=s.at(766,133)
    a.rect(0,0,436,420,CREAM,RULE,1.2,8)
    a.label(24,24,'PROXY TEAM',INDIGO,15)
    a.text(23,62,'Contact number',30,INK,'serif')
    a.text(24,113,'Listed on the proxy access page',20,GRAY)
    rule(a,24,162,389)
    alert(a,24,190,47)
    a.text(86,194,'Proxy access page',24,INK,'bold')
    pill(a,86,243,'Certificate expired',False)
    if t>=stamp:
        y=330-4*(1-ease((t-stamp)/.18))
        a.rect(24,y,388,51,None,RUST,2.4,4)
        a.track(83,y+16,'PAGE UNAVAILABLE',19,RUST,'monob',1.8)
    return s.im
