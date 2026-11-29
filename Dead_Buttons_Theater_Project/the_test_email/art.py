"""Draw the mail test, forwarding path, and uptime report."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2c3741'
DARK='#2c3741'
PAPER='#f3e6cc'
CREAM='#fff7e7'
BLUE='#41627a'
RUST='#a64e3b'
TEAL='#3e6855'
MINT='#dce8db'
GOLD='#f1ca83'
SALMON='#efaa90'
GRAY='#575b56'
RULE='#c8b99d'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a2d7d4','Harry':GOLD,'Kumar':'#c9dcb4'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,name,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,name,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e6dac8',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,121,sub,17,GRAY)


def envelope(s,x,y,w,h,fill=CREAM,ink=BLUE):
    s.rect(x,y,w,h,fill,ink,1.7,4)
    s.line([(x+1,y+2),(x+w/2,y+h*.61),(x+w-1,y+2)],ink,1.65)
    s.line([(x+1,y+h-2),(x+w*.36,y+h*.48)],ink,1.1)
    s.line([(x+w-1,y+h-2),(x+w*.64,y+h*.48)],ink,1.1)


@lru_cache(maxsize=2)
def mail_plate(external):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Send a test email','Mail delivery check')
    s.rect(28,163,500,305,CREAM,RULE,1,8)
    s.label(49,186,'RECIPIENT',BLUE,12)
    s.rect(48,219,457,52,CREAM,RUST if external else RULE,1.3,5)
    s.text(61,234,'test@customer.example' if external else 'brain@office.example',20,INK,'mono')
    s.text(49,299,'Staff addresses only.' if external else 'Test delivered to staff inbox.',18,
           RUST if external else TEAL,'bold')
    rule(s,49,345,453)
    s.rect(48,382,169,40,'#ddd7cc' if external else BLUE,RULE,1,5)
    if external:
        padlock(s,61,395,GRAY)
    s.text(85 if external else 76,393,'Send Test',17,GRAY if external else CREAM,'bold')

    s.rect(551,163,272,305,'#eadcc0',RULE,1,8)
    s.label(571,186,'LAST DELIVERED MESSAGE',BLUE,12)
    envelope(s,570,221,49,33,CREAM,TEAL)
    s.text(570,283,'Delivery test',26,INK,'serif')
    rule(s,570,330,229)
    s.text(570,359,'Brain’s staff inbox',18,TEAL,'bold')
    return im


def mail(t,b,by_key,events):
    im=mail_plate(t>=by_key['customer']['speech_end']-.13)
    if b['key'] not in {'click','staff'}:
        return im
    im=im.copy()
    s=Surface(im)
    at=events['click']
    f=ease((t-at+.35)/.35)
    x,y=206-76*f,251+150*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.78)
    return im


def route(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Mail delivery check','Where the test message went','Delivery path')
    for x,title,detail in ((28,'Payment app','Test message'),(315,'Staff inbox','Brain'),(602,'Customer inbox','External test')):
        s.rect(x,167,222,214,CREAM,RULE,1,7)
        s.text(x+16,190,title,22,INK,'serif')
        s.text(x+16,225,detail,16,GRAY)
        rule(s,x+16,259,189)
    s.line([(255,240),(305,240)],BLUE,2.5)
    s.poly([(303,234),(303,246),(312,240)],BLUE)
    s.text(330,280,'Received internally',17,TEAL,'bold')
    if t>=events['forward']:
        s.line([(540,240),(592,240)],RUST,2.5)
        s.poly([(589,234),(589,246),(598,240)],RUST)
        progress=ease((t-events['forward'])/(events['delivered']-events['forward']))
        envelope(s,472+168*progress,302,37,26,'#e9c891',RUST)
        s.text(330,348,'Manual forward',15,RUST,'bold')
    if t>=events['delivered']:
        s.rect(617,276,188,62,MINT,r=5)
        s.text(630,293,'Received',18,TEAL,'bold')
    s.label(28,425,'TEST MESSAGE ONLY',GRAY,12)
    return im


def inbox():
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Customer test inbox','Fwd: Delivery test','New message')
    s.rect(29,163,793,305,CREAM,RULE,1,8)
    envelope(s,48,186,51,36,CREAM,TEAL)
    s.text(117,192,'Forwarded by Brain',24,INK,'bold')
    rule(s,48,250,750)
    s.label(50,278,'ORIGINAL SUBJECT',BLUE,12)
    s.text(48,307,'Delivery test',24,INK,'serif')
    s.text(48,367,'Mail delivery check.',18,GRAY)
    return im


def report(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','Mail uptime report','External delivery test')
    s.rect(28,163,794,306,CREAM,RULE,1,8)
    s.label(48,186,'TEST RESULT',BLUE,12)
    s.text(47,217,'Message reached the customer test inbox',24,INK,'serif')
    rule(s,48,273,750)
    s.label(48,292,'DELIVERY METHOD',BLUE,12)
    s.text(47,320,'Manual forward by Brain',23,INK,'bold')
    if t>=events['note']:
        text='Brain’s vacation days'
        count=1+int((t-events['note'])*76)
        s.rect(47,382,749,52,'#f0dcc0',r=5)
        s.label(61,400,'SCHEDULED DOWNTIME',RUST,12)
        s.text(249,396,text[:count],21,RUST,'bold')
    return im


TITLE_BG=grain(1280,720,'#efe0c4',3201,1.6)


def tray(s,x,y,w,label):
    s.rect(x+8,y+9,w,109,'#334e63',r=6)
    s.rect(x,y,w,109,CREAM,INK,1.5,6)
    s.rect(x+2,y+69,w-4,38,'#ddc59e',r=4)
    s.label(x+17,y+82,label,BLUE,13)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(730,0),(1280,0),(1280,720),(683,720)],BLUE)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,88,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,554)
    s.text(57,229,'The Test',98,INK,'serif')
    s.text(55,344,'Email.',112,RUST,'italic')
    rule(s,62,585,550)
    s.label(63,614,'EPISODE 32',BLUE,16)
    tray(s,778,171,333,'STAFF INBOX')
    tray(s,829,379,333,'CUSTOMER TEST INBOX')
    f=ease((t-.19)/.95)
    envelope(s,863+46*f,275+60*f,179,98,'#e8c68e',RUST)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(750,0),(1280,0),(1280,720),(703,720)],BLUE)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,104,'Debugging Theater',29,INK,'serif')
    s.text(56,218,'The Test',96,INK,'serif')
    s.text(55,331,'Email.',105,RUST,'italic')
    rule(s,63,498,600)
    s.label(64,525,'EPISODE 32',BLUE,16)

    s.rect(775,148,441,417,'#354e61',r=8)
    a=s.at(763,136)
    a.rect(0,0,441,417,CREAM,RULE,1.2,8)
    a.label(24,25,'MAIL UPTIME REPORT',BLUE,15)
    a.text(24,76,'Delivery test',29,INK,'serif')
    a.text(24,121,'Forwarded by Brain',23,TEAL,'bold')
    rule(a,24,173,391)
    a.label(24,201,'SCHEDULED DOWNTIME',RUST,13)
    a.text(24,236,'Brain’s vacation days',25,INK,'serif')
    if t>=stamp:
        y=322-4*(1-ease((t-stamp)/.18))
        a.rect(24,y,392,51,None,RUST,2.4,4)
        a.track(112,y+16,'MANUAL FORWARD',19,RUST,'monob',1.6)
    return s.im
