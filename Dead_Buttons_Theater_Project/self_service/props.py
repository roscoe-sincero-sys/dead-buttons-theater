"""The fictional payment request, Pinky's inbox and the brochure."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,clock,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#66594d'
PANEL='#faf3e6'
MUTED='#6e6559'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.45,2);s.line([(17,24),(27,24)],CREAM,1.4)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#eee1d1','sans','rt')
    return im


def heading(s,title,note):
    s.text(28,77,title,40,INK,'serif');s.text(31,137,note,18,MUTED,'book');edge(s,31,173,789)


def ring(s,x,y,age,ink=TEAL):
    if 0<=age<.36:
        r=5+54*age;s.ell(x-r,y-r,r*2,r*2,None,ink,2.4 if age<.20 else 1.0)


def envelope(s,x,y,w,h):
    s.rect(x,y,w,h,'#ecd5a8',INK,1.6,4)
    s.line([(x+2,y+2),(x+w*.5,y+h*.65),(x+w-2,y+2)],INK,1.65)
    s.line([(x+2,y+h-2),(x+w*.32,y+h*.42)],'#a78c6e',1.2)
    s.line([(x+w-2,y+h-2),(x+w*.68,y+h*.42)],'#a78c6e',1.2)


@lru_cache(maxsize=1)
def portal_bg():
    im=shell('Pinky','Customer portal');s=Surface(im)
    heading(s,'Payment options','Invoice TEST-1042 · $1.00 · Test mode')
    for i,(title,detail) in enumerate((('Pay online','Online payment is unavailable.'),('Request a payment','A staff member will call you.'))):
        x=29+i*404
        s.rect(x,207,389,213,('#ecebe2','#e9eddf')[i],'#c4c4b3',1.1,6)
        s.text(x+20,230,title,29,INK,'serif');s.text(x+21,287,detail,18,MUTED,'book')
    s.rect(50,346,346,47,'#e0ded8','#c7c2b6',1,5);padlock(s,67,362,'#908a7e');s.text(223,361,'Pay Now',19,'#847e72','bold','mt')
    s.rect(455,347,343,48,BLUE,r=5);s.text(627,363,'Request a payment',20,CREAM,'bold','mt')
    return im


def portal(t,b,events):
    im=portal_bg().copy();s=Surface(im);at=events['submit']
    if t>=at+.18:
        s.rect(433,207,389,213,'#e5eddd','#b8c6ad',1.12,6)
        s.ell(454,229,42,42,'#d4e4cc',TEAL,1.05);check(s,465,241,21,TEAL,2.8)
        s.text(511,236,'Request submitted',26,TEAL,'serif')
        s.text(455,303,'Your reference is PAY-119.',20,INK,'book')
        s.text(455,350,'Please wait for a callback.',19,MUTED,'book')
    if b['key']=='click':
        q=ease((t-at+1.2)/.99);x,y=521+119*q,414-47*q;cursor(s,x,y,.91);ring(s,x,y,t-at,'#ae835b')
    if b['key']=='submitted' and events['mail']<=t<events['mail']+.45:
        x=603;y=441;s.rect(x,y,215,36,'#364c4c',r=5);envelope(s,x+11,y+9,20,14);s.text(x+42,y+10,'New message',15,CREAM,'bold')
    return im


@lru_cache(maxsize=1)
def mail_bg():
    im=shell('Pinky','Staff inbox','#f6ead5');s=Surface(im)
    s.track(32,61,'PINKY’S INBOX',13,TEAL,tracking=1.5);s.text(29,93,'New payment request',42,INK,'serif');edge(s,31,156,789)
    s.text(32,182,'From: Payments portal',18,MUTED,'bold');s.text(32,215,'To: Pinky',18,MUTED,'bold')
    s.rect(31,270,789,154,'#fff3db','#cabb9f',1.15,5);envelope(s,50,295,55,35)
    s.text(127,293,'PAY-119  ·  Invoice TEST-1042',24,INK,'serif');s.text(127,348,'Call the customer to take the payment.',18,MUTED,'book')
    return im


def mail(t,b):
    im=mail_bg().copy();s=Surface(im)
    if b['key']=='me':
        p=ease((t-b['start'])/.34);s.rect(24,207,104+35*p,31,None,RUST,2.3,4)
        s.text(127,386,'Assigned to Pinky',17,TEAL,'bold')
    return im


PAPER_BG=grain(W,H,'#efdeb9',11901,1.7)


def sheet(title,kicker):
    im=PAPER_BG.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dbbc8a');s.track(28,14,kicker,13,INK,tracking=1.45)
    s.text(30,77,title,42,INK,'serif');edge(s,32,151,787)
    return im,s


def flow(t,b):
    im,s=sheet('How the request works','HARRY’S NOTES')
    for i,(title,sub,color) in enumerate((('Customer','Submits the request',TEAL),('Portal','Emails Pinky',BLUE),('Pinky','Calls the customer',RUST))):
        x=31+i*268
        s.rect(x,217,251,154,'#fcf0d1','#c9b699',1.15,5)
        s.label(x+17,235,f'STEP {i+1}',color,12);s.text(x+16,271,title,28,INK,'serif');s.text(x+17,326,sub,17,MUTED,'book')
    for i in (0,1):
        x=282+i*268;s.line([(x-8,295),(x+17,295)],TEAL,2.3);s.poly([(x+12,288),(x+24,295),(x+12,302)],TEAL)
    if b['key'] in ('wait','button'):
        edge(s,32,415,787,'#c2ad8b');s.text(32,437,'Payment happens on the callback.',19,RUST,'italic')
    return im


def hours(t,b):
    im,s=sheet('When can I make a payment?','DRAFT BROCHURE')
    for x,title,tint in [(32,'CUSTOMER PORTAL','#e5ead7'),(436,'PAYMENT OPERATOR','#f5e7cd')]:
        s.rect(x,196,384,225,tint,'#bfb59a',1.1,5);s.label(x+20,219,title,TEAL if x==32 else RUST,13)
    s.text(52,258,'Open 24 hours',35,TEAL,'serif');s.text(53,337,'Can accept a request',19,MUTED,'book')
    clock(s,749,318,46,12,0);s.text(456,257,'Pinky',37,INK,'serif');s.text(458,337,'Lunch at noon',19,RUST,'book')
    if b['key']=='write' and t>=b['captions'][1][0]:
        q=ease((t-b['captions'][1][0])/.5);edge(s,458,371,129*q,RUST,2.3)
    return im


@lru_cache(maxsize=1)
def request_bg():
    im=shell('Kumar','Payment request queue');s=Surface(im)
    heading(s,'Payment request PAY-119','Invoice TEST-1042 · Test mode')
    for i,(title,status,color,bg) in enumerate([('Request status','Complete',TEAL,'#e5ecdc'),('Payment status','Unpaid',RUST,'#f4e8d8')]):
        x=31+403*i;s.rect(x,205,389,140,bg,'#c7bdab',1.15,5)
        s.label(x+19,227,title.upper(),MUTED,12);s.text(x+19,265,status,38,color,'serif')
        if i==0:check(s,x+333,273,26,TEAL,3.2)
    edge(s,30,380,792)
    s.text(33,406,'Assigned to Pinky',20,INK,'bold')
    return im


def request(t,b,events):
    im=request_bg().copy();s=Surface(im);at=events['away'];away=t>=at
    if b['key'] in ('question','of_course','tag'):
        if away:chip(s,618,403,'PINKY: AT LUNCH','#efdfc3',RUST)
        else:
            s.rect(626,399,194,42,BLUE,r=5);s.text(722,411,'Set out to lunch',17,CREAM,'bold','mt')
        if b['key']=='of_course':
            p=ease((t-at+1.05)/.92);x,y=559+151*p,452-31*p
            cursor(s,x,y,.88);ring(s,x,y,t-at)
    else:s.text(821,409,'Awaiting callback',17,MUTED,'book','rt')
    return im


def brochure(t,b):
    im,s=sheet('Self-service payments','BROCHURE PROOF')
    s.rect(33,188,787,244,'#f7ebcb','#bfaa89',1.15,5)
    s.rect(45,201,763,81,'#426757',r=4)
    s.text(62,219,'Open 24 hours',38,CREAM,'serif')
    s.text(63,309,'Request a payment anytime.',26,INK,'book')
    s.text(64,370,'Payment status: Unpaid',17,RUST,'book')
    q=ease((t-b['start']-.91)/.52)
    if q>.03:edge(s,63,377,185*q,RUST,2.3)
    s.label(34,452,'DRAFT','#786853',13)
    return im
