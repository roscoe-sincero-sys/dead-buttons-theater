"""Draw the sign-in screen, occupied seat, and Harry's availability note."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2b3741'
DARK='#2b3741'
PAPER='#f2e4ca'
CREAM='#fff7e6'
BRICK='#78544f'
RUST='#a34b38'
TEAL='#3c6757'
MINT='#dce8da'
GOLD='#f0cb83'
SALMON='#f0aa90'
GRAY='#575b56'
RULE='#c7b89d'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a4d8d4','Harry':GOLD,'Kumar':'#c9dcb3'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,name,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,name,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e6d9c8',12)
    s.text(28,66,title,38,INK,'serif')
    s.text(31,121,sub,17,GRAY)


def badge(s,x,y,label,positive):
    ink=TEAL if positive else RUST
    s.rect(x,y,s.tw(label,16,'bold')+43,32,MINT if positive else '#f1dbc7',r=15)
    s.ell(x+13,y+12,7,7,ink)
    s.text(x+27,y+7,label,16,ink,'bold')


@lru_cache(maxsize=1)
def login_plate():
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Sign in','Customer test account')
    s.rect(28,162,493,305,CREAM,RULE,1,8)
    s.label(48,188,'PINKY’S SCREEN',BRICK,12)
    s.text(48,227,'Zero seats available',29,INK,'serif')
    s.text(48,277,'All licensed sessions are in use.',18,GRAY)
    rule(s,48,326,453)
    s.rect(48,380,158,40,'#ddd7ca','#c1b9ab',1,5)
    padlock(s,61,393,GRAY)
    s.text(86,391,'Sign In',17,GRAY,'bold')

    s.rect(543,162,280,305,'#ecdfc2',RULE,1,8)
    s.label(563,187,'LICENSE',BRICK,12)
    badge(s,563,222,'Active',True)
    rule(s,563,280,240)
    s.text(563,307,'1 seat',39,INK,'serif')
    s.text(563,371,'0 available',21,RUST,'bold')
    return im


def login(t,b,events):
    im=login_plate()
    if b['key'] not in {'click','same'}:
        return im
    im=im.copy()
    s=Surface(im)
    at=events['click']
    f=ease((t-at+.35)/.35)
    x,y=148-34*f,289+112*f
    if 0<=t-at<.27:
        r=6+18*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.78)
    return im


@lru_cache(maxsize=1)
def occupancy():
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','License seat','One person can sign in at a time')
    s.rect(28,162,391,302,CREAM,RULE,1,8)
    s.label(48,187,'CURRENT SESSION',BRICK,12)
    s.text(47,225,'Brain',45,INK,'serif')
    badge(s,48,292,'Signed in',True)
    rule(s,48,353,350)
    s.text(48,381,'1 of 1 seats in use',19,GRAY)
    s.rect(432,162,391,302,'#ecdfc4',RULE,1,8)
    s.label(452,186,'CUSTOMER PAYMENT TEST',BRICK,12)
    s.text(450,226,'Pinky',45,INK,'serif')
    badge(s,452,292,'Waiting for a seat',False)
    rule(s,452,353,350)
    s.text(452,381,'Sign in to start the test',19,GRAY)
    return im


def notes(t,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','Seat availability','Payment portal')
    s.rect(28,162,794,306,CREAM,RULE,1,8)
    s.label(49,188,'CURRENTLY SIGNED IN',BRICK,12)
    s.text(48,216,'Brain',28,INK,'serif')
    rule(s,48,267,752)
    s.label(49,292,'WHEN BRAIN WILL SIGN OUT',BRICK,12)
    if t>=by_key['condition']['speech_end']-.12:
        s.text(48,321,'After Pinky signs in',24,INK,'bold')
    if t>=events['type']:
        msg='Available after verification'
        count=1+int((t-events['type'])*61)
        s.rect(47,379,454,53,'#efddc1',r=5)
        s.text(61,393,msg[:count],21,RUST,'bold')
    return im


TITLE_BG=grain(1280,720,'#efdfc3',3101,1.6)


def office_chair(s,x,y):
    a=s.at(x,y)
    a.ell(3,324,355,41,'#694842')
    a.line([(171,250),(171,322)],'#3b3e44',12)
    a.line([(171,321),(94,341),(54,343)],'#3b3e44',10)
    a.line([(171,321),(241,343),(287,342)],'#3b3e44',10)
    a.line([(171,321),(172,354)],'#3b3e44',9)
    for dx,dy in ((49,341),(166,350),(280,340)):
        a.ell(dx,dy,17,17,INK)
    a.line([(189,148),(191,225),(173,248)],'#3b3e44',13)
    a.rect(77,17,210,166,'#b08b57',INK,2.3,25)
    a.rect(87,20,189,147,'#dfb877',INK,2,22)
    a.rect(100,34,163,121,None,'#b78851',1.5,19)
    a.poly([(71,209),(242,206),(301,229),(282,262),(61,265),(44,244)],'#b18551',INK,2.2)
    a.poly([(71,209),(242,206),(296,229),(275,247),(64,250),(47,235)],'#e5c088',INK,1.6)
    a.line([(48,151),(45,222),(64,238)],'#3b3e44',8)
    a.line([(289,151),(291,214),(278,239)],'#3b3e44',8)
    a.rect(22,137,81,17,INK,r=7)
    a.rect(264,137,72,17,INK,r=7)
    a.rect(119,74,130,45,CREAM,RULE,1.2,4)
    a.label(135,91,'RESERVED',RUST,15)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(730,0),(1280,0),(1280,720),(682,720)],BRICK)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,553)
    s.text(56,227,'One',109,INK,'serif')
    s.text(55,344,'Seat.',111,RUST,'italic')
    rule(s,62,585,550)
    s.label(63,614,'EPISODE 31',BRICK,16)
    shift=24*(1-ease((t-.17)/.86))
    office_chair(s,790+shift,172)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(750,0),(1280,0),(1280,720),(704,720)],BRICK)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,104,'Debugging Theater',29,INK,'serif')
    s.text(56,215,'One',103,INK,'serif')
    s.text(55,328,'Seat.',107,RUST,'italic')
    rule(s,63,499,598)
    s.label(64,527,'EPISODE 31',BRICK,16)

    s.rect(775,150,439,414,'#674740',r=8)
    a=s.at(763,138)
    a.rect(0,0,439,414,CREAM,RULE,1.2,8)
    a.label(24,24,'LICENSE SEAT',BRICK,15)
    a.text(24,68,'Brain',41,INK,'serif')
    badge(a,24,123,'Signed in',True)
    rule(a,24,187,390)
    a.label(24,215,'NEXT AVAILABLE',BRICK,13)
    a.text(24,249,'After verification',27,INK,'serif')
    if t>=stamp:
        y=326-4*(1-ease((t-stamp)/.18))
        a.rect(24,y,391,52,None,RUST,2.4,4)
        a.track(138,y+16,'OCCUPIED',20,RUST,'monob',2)
    return s.im
