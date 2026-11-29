"""Checkout, replay, and refund screens used in the fictional call."""
import math
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,cover,edge,check,chip,paper_receipt,DESK,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#3d615e'
PANEL='#faf4e5'
MUTED='#5e6f67'


def shell(who,context,url):
    im=Image.new('RGB',(px(W),px(H)),PANEL);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(12,9,20,13,None,CREAM,1.5,2);s.line([(17,25),(27,25)],CREAM,1.25)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#deebe2','sans','rt')
    s.rect(0,35,W,35,'#e6e8de')
    for i,c in enumerate(('#91a49b','#acb9ac','#c1c8ba')):s.ell(16+13*i,49,7,7,c)
    padlock(s,77,46,'#68827a');s.text(99,47,url,13,'#52736a')
    edge(s,0,69,W,'#c2cec1');return im


def heading(s,head,note):
    s.text(27,94,head,41,INK,'serif');s.text(30,151,note,18,MUTED,'book');edge(s,29,185,793,'#cfccba')


def spin(s,x,y,t,ink=TEAL,r=9):
    angle=(t*275)%360;s.ell(x-r,y-r,2*r,2*r,None,'#bdc9b6',1.4)
    s.arc(x-r,y-r,2*r,2*r,angle,angle+100,ink,2.6)


def button(s,x,y,w,label,active=True,pressed=False):
    if active:
        s.rect(x,y+4,w,48,'#2a4c61',r=5)
        d=2 if pressed else 0;s.rect(x,y+d,w,47,'#2d5274' if pressed else BLUE,r=5);s.text(x+w/2,y+14+d,label,20,CREAM,'bold','mt')
    else:
        s.rect(x,y,w,48,'#e4e5dd','#c5c9bf',1,5);padlock(s,x+14,y+16,'#89958d');s.text(x+w/2+7,y+14,label,19,'#828e83','bold','mt')


def ring(s,x,y,age,ink=RUST):
    if 0<=age<.34:
        r=6+53*age;s.ell(x-r,y-r,2*r,2*r,None,ink,2.3 if age<.20 else 1.05)


@lru_cache(maxsize=1)
def payment_form():
    im=shell('Pinky','Customer test account','payments.example.test / invoice');s=Surface(im)
    heading(s,'Pay this invoice','Customer account · Test mode')
    s.rect(29,215,387,219,'#f4ead3','#d1c19f',1.2,6)
    s.label(50,238,'INVOICE TEST-1042','#725b46',13);s.text(49,285,'$1.00',56,INK,'serif');edge(s,51,361,344)
    s.text(50,387,'No real charge',16,MUTED)
    s.rect(443,215,379,219,'#edf0e7','#c2cbbc',1.2,6);s.text(464,238,'Payment',29,INK,'serif');s.text(465,282,'Amount due  ·  $1.00',18,MUTED)
    return im


def payment(t,b,events):
    im=payment_form().copy();s=Surface(im)
    impacts=[events[key] for key in ('first','second','third','fourth')]
    last=max((k for k in impacts if k<=t),default=-1)
    button(s,464,317,335,'Pay Now',True,0<=t-last<.09)
    if t>=impacts[0]+.11:
        spin(s,477,397,t);s.text(501,389,'Payment is processing…',18,TEAL,'bold')
    p=ease((t-impacts[0]+1.14)/.95);x=550+102*p;y=399-58*p
    cursor(s,x,y,.92)
    for at in impacts:ring(s,x,y,t-at,'#b88154')
    return im


@lru_cache(maxsize=1)
def receipt_bg():
    im=shell('Pinky','Customer test account','payments.example.test / receipts');s=Surface(im)
    heading(s,'Payment confirmations','Invoice TEST-1042 · Test mode')
    return im


def receipts(t,events):
    im=receipt_bg().copy();s=Surface(im);count=0
    for i in range(4):
        age=t-events[f'receipt_{i+1}'];q=ease(age/.28)
        if age<0:continue
        count+=1;x=31+i*202;y=222+29*(1-q)
        s.rect(x+4,y+5,188,135,'#ddd4bf',r=5)
        paper_receipt(s,x,y,188,135,i+1)
        s.text(x+14,y+75,'TEST-1042',15,MUTED,'mono')
        check(s,x+15,y+100,14,TEAL,2)
        s.text(x+35,y+98,'Accepted',14,TEAL,'bold')
    s.rect(31,384,790,54,'#e7eee0','#bccbb7',1.05,4)
    s.text(49,400,f'{count} accepted test payment'+('' if count==1 else 's'),20,TEAL,'bold')
    s.text(797,397,f'${count:.2f} total',26,INK,'serif','rt')
    return im


REPLAY_BG=grain(W,H,'#e9dbb9',4899,1.5)


def replay(t,b,events):
    im=REPLAY_BG.copy();s=Surface(im)
    s.rect(0,0,W,37,NAV);s.ell(16,15,8,8,SALMON);s.track(38,13,'MEETING RECORDING',13,CREAM,tracking=1.4)
    s.text(29,73,'Instructions to Pinky',42,INK,'serif');edge(s,31,135,790)
    s.rect(30,166,793,78,'#d1d6c5','#b3b49d',1,5)
    for i in range(116):
        x=44+i*6.64;peak=5+21*abs(math.sin(i*.73)*math.cos(i*.173));s.line([(x,204-peak),(x,204+peak)],'#75988b',1.35)
    p=ease((t-b['start']-.23)/1.48);xx=799-752*p
    s.line([(xx,156),(xx,252)],RUST,2.2);s.poly([(xx-6,149),(xx+6,149),(xx,160)],RUST)
    for i,(label,click) in enumerate([('“Click it.”','1 click'),('“Click again.”','1 click'),('“Give it a double-click.”','2 clicks')]):
        x=30+266*i;s.rect(x,280,260,139,'#f9efd3','#cebb98',1.15,5)
        s.label(x+14,299,f'INSTRUCTION 0{i+1}',RUST,12)
        s.text(x+14,340,label,19,INK,'book');s.text(x+14,385,click,17,TEAL,'bold')
    return im


@lru_cache(maxsize=2)
def refund_bg(owner):
    im=shell('Brain' if owner else 'Pinky','Refund review','payments.example.test / refund');s=Surface(im)
    heading(s,'Refund extra test payments',('Account owner: Brain' if owner else 'Customer account: Pinky'))
    s.rect(29,218,795,125,'#f5ecd8','#cdbc9f',1.15,6)
    s.label(47,238,'INVOICE TEST-1042','#745e4c',13);s.text(47,273,'3 extra test payments',28,INK,'serif');s.text(797,267,'$3.00',37,INK,'serif','rt')
    edge(s,29,368,795,'#c7c9b8')
    return im


def refund(t,b,events):
    owner=b['key'] in ('try','move','fingers','hands','notes');at=events['refund'];processing=owner and t>=at+.10
    im=refund_bg(owner).copy();s=Surface(im)
    if processing:
        s.rect(29,398,795,57,'#e4ecdf','#b9c9b4',1.05,5)
        spin(s,55,426,t);s.text(82,416,'Refund is processing…',20,TEAL,'bold')
        s.text(802,420,'One request submitted',17,MUTED,'sans','rt')
    else:
        button(s,605,399,217,'Refund $3.00',owner,owner and 0<=t-at<.10)
        s.text(30,416,'Only the account owner can issue refunds.' if not owner else 'Review before sending',17,MUTED,'book')
    click=at if owner else events['grey_refund']
    if not processing or t<at+.33:
        if owner:q=ease((t-b['start'])/.43)
        else:q=ease((t-click+.63)/.54)
        x=532+175*q;y=401+23*q;ring(s,x,y,t-click,TEAL if owner else RUST);cursor(s,x,y,.90)
    return im


@lru_cache(maxsize=1)
def mouse_plate():
    source=Image.open(DESK).convert('RGB');return cover(source,W,H,(.58,.55),1.04)


def mouse_watch(t,b):
    im=mouse_plate().copy();s=Surface(im)
    s.rect(15,15,193,34,NAV,r=5);s.track(26,26,'BRAIN’S MOUSE',13,CREAM,tracking=1.4)
    # A hold on the motionless mouse leaves room for the joke to land.
    p=ease((t-b['start']-.61)/.44)
    if p>.01:
        s.rect(17,408+12*(1-p),314,69,'#293e36',r=5)
        s.label(31,421+12*(1-p),'REFUND IS PROCESSING',CREAM,13)
        s.text(31,445+12*(1-p),'Clicks since the refund: 0',17,'#e8d9b4','book')
    return im
