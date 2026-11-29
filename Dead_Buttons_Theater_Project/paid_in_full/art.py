"""Draw the paid receipt, expired license, and closed billing inbox."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2c3740'
DARK='#2c3740'
PAPER='#f0e4ca'
CREAM='#fff7e6'
OLIVE='#56654c'
RUST='#a94b39'
TEAL='#3c6854'
MINT='#dce9dc'
SALMON='#f1a98f'
GOLD='#f1cb84'
GRAY='#565b55'
RULE='#c6b89c'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a2d8d3','Harry':GOLD,'Kumar':'#c9dcb2'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,label,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,label,17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e5dac9',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,121,sub,17,GRAY)


def status(s,x,y,label,positive):
    ink=TEAL if positive else RUST
    w=s.tw(label,16,'bold')+45
    s.rect(x,y,w,32,MINT if positive else '#f1ddc9',r=15)
    s.ell(x+14,y+12,7,7,ink)
    s.text(x+29,y+7,label,16,ink,'bold')


def disabled(s,x,y,w,label):
    s.rect(x,y,w,39,'#ded8ca','#c0b7a9',1,5)
    padlock(s,x+13,y+12,GRAY)
    s.text(x+36,y+10,label,17,GRAY,'bold')


def receipt(s,x,y,w=278):
    h=278
    bottom=[(x+w*i/18,y+h+(7 if i%2 else 0)) for i in range(18,-1,-1)]
    s.poly([(x,y),(x+w,y),*bottom],CREAM,RULE,1.4)
    s.label(x+18,y+20,'RENEWAL RECEIPT',OLIVE,13)
    s.label(x+18,y+48,'R-1048',GRAY,11)
    for i in range(14):
        rule(s,x+18+i*(w-36)/14,y+78,(w-36)/24)
    s.text(x+18,y+101,'License renewal',24,INK,'serif')
    s.text(x+17,y+140,'$240.00',45,INK,'serif')
    rule(s,x+18,y+208,w-36)
    status(s,x+18,y+226,'Paid',True)


def click(s,t,at,start,target):
    f=ease((t-at+.32)/.32)
    x=start[0]+(target[0]-start[0])*f
    y=start[1]+(target[1]-start[1])*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.65)
    cursor(s,x,y,.78)


@lru_cache(maxsize=1)
def license_plate():
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Activate license','Renewal')
    s.rect(28,161,490,307,CREAM,RULE,1,8)
    s.label(48,186,'APP LICENSE',OLIVE,12)
    status(s,48,216,'Expired',False)
    rule(s,48,267,450)
    s.label(48,290,'ACTIVATION KEY',GRAY,12)
    s.rect(48,318,449,42,CREAM,RULE,1,5)
    s.text(60,328,'Enter the key from the vendor',16,GRAY)
    disabled(s,48,391,161,'Activate')
    s.rect(536,161,287,307,'#e9dbbe',RULE,1,8)
    receipt(s.at(552,175,.91),0,0)
    return im


def activation(t,b,events):
    im=license_plate()
    if b['key'] in {'activate','grey'}:
        im=im.copy()
        click(Surface(im),t,events['activate'],(177,355),(124,411))
    return im


def contact(t,b,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    key=b['key']
    closed=t>=by_key['archive']['speech_end']-.22
    window(s,'Vendor account','Billing contact','Activation key delivery')
    s.rect(28,162,491,307,CREAM,RULE,1,8)
    s.label(48,186,'CURRENT ADDRESS',OLIVE,12)
    s.rect(47,219,451,53,CREAM,RULE,1,5)
    s.text(60,235,'old-finance@example.test',20,INK,'mono')
    s.text(48,296,'Verify the old address to change it.',18,GRAY)
    rule(s,48,339,449)
    disabled(s,48,375,171,'Change Email')

    s.rect(540,162,282,307,'#ede0c3',RULE,1,8)
    s.label(558,186,'KEY EMAIL',OLIVE,12)
    s.text(558,227,'Old finance inbox',25,INK,'serif')
    rule(s,558,274,247)
    if closed:
        status(s,558,297,'Mailbox closed',False)
    else:
        s.text(558,297,'Sent to billing contact',17,GRAY)
    if key in {'transfer','days'}:
        s.text(558,373,'Contact change pending',17,RUST,'bold')
    if key in {'click','archive'}:
        click(s,t,events['contact'],(168,287),(193,245))
    return im


def report(t,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','Today’s status update','License renewal')
    s.rect(28,162,490,307,CREAM,RULE,1,8)
    s.label(48,187,'RENEWAL PAYMENT',OLIVE,12)
    if t>=events['record']:
        line='Vendor payment successful.'
        written=max(1,int((t-events['record'])*65)+1)
        s.text(48,225,line[:written],21,TEAL,'bold')
    elif t>=by_key['proof']['speech_end']-.15:
        s.text(48,225,'Receipt attached',20,GRAY)
    rule(s,48,297,450)
    s.label(48,325,'APP LICENSE',OLIVE,12)
    if t>=by_key['app']['speech_end']-.15:
        status(s,48,361,'Expired',False)
    s.rect(536,161,287,307,'#e9dbbe',RULE,1,8)
    receipt(s.at(552,175,.91),0,0)
    return im


TITLE_BG=grain(1280,720,'#efe0c1',2801,1.58)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(733,0),(1280,0),(1280,720),(681,720)],OLIVE)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,555)
    s.text(56,229,'Paid in',102,INK,'serif')
    s.text(55,344,'Full.',112,RUST,'italic')
    rule(s,62,585,550)
    s.label(63,613,'EPISODE 28',OLIVE,16)

    shift=28*(1-ease((t-.18)/.81))
    s.rect(802+shift,159,365,378,'#43523f',r=6)
    receipt(s.at(788+shift,142,1.31),0,0)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(750,0),(1280,0),(1280,720),(701,720)],OLIVE)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,104,'Debugging Theater',29,INK,'serif')
    s.text(56,218,'Paid in',98,INK,'serif')
    s.text(55,330,'Full.',108,RUST,'italic')
    rule(s,63,499,599)
    s.label(64,528,'EPISODE 28',OLIVE,16)

    s.rect(777,147,436,423,'#43533e',r=8)
    a=s.at(765,135)
    a.rect(0,0,436,423,CREAM,RULE,1.2,8)
    a.label(24,24,'RENEWAL STATUS',OLIVE,15)
    rule(a,24,62,389)
    a.text(24,91,'Vendor payment',28,INK,'serif')
    status(a,24,139,'Paid',True)
    rule(a,24,204,389)
    a.text(24,230,'App license',28,INK,'serif')
    status(a,24,277,'Expired',False)
    if t>=stamp:
        y=343-4*(1-ease((t-stamp)/.18))
        a.rect(24,y,388,48,None,OLIVE,2.5,4)
        a.track(73,y+15,'RECEIPT ATTACHED',19,OLIVE,'monob',1.8)
    return s.im
