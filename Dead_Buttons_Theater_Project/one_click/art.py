"""Paper receipts and the illustrated cover and runbook for Please Click Once."""
import math, sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface, SIZE, px, ease, grain, cursor, padlock, cover

INK='#20383b'
DARK='#17282d'
PAPER='#f0e1bd'
CREAM='#fff4db'
RUST='#a04b37'
SALMON='#f4ad88'
GOLD='#efc37a'
TEAL='#2c705d'
MINT='#e2ead9'
BLUE='#366990'
RULE='#c8b8a0'
CAST_COLORS={'Brain':'#f6ac90','Pinky':'#9bd9d3','Harry':'#f1c77c','Kumar':'#c5d9b2'}
DESK=SERIES/'for_the_record'/'Classic wired mouse on sunlit teal desk.png'


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def check(s,x,y,w,c=TEAL,weight=3):
    s.line([(x,y+.45*w),(x+.32*w,y+.76*w),(x+w,y)],c,weight)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+24;s.rect(x,y,w,26,bg,r=5);s.label(x+12,y+8,text,fg,12)


def paper_receipt(s,x,y,w,h,index,scale=1):
    p=s.at(x,y,scale)
    teeth=[(w-i*w/12,h-(6 if i%2 else 0)) for i in range(13)]
    p.poly([(0,0),(w,0),(w,h),*teeth,(0,h)],'#fff3d6','#99856a',1.25)
    p.label(14,11,f'RECEIPT {index:02}',RUST,13)
    p.text(w-12,26,'$1.00',25,INK,'serif','rt')
    edge(p,13,h-20,w-27,'#c6b396',1)


COVER=grain(1280,720,'#efe0bf',4190,2.0)
c=Surface(COVER)
c.poly([(642,0),(1280,0),(1280,720),(553,720)],'#347269')
c.poly([(666,0),(690,0),(602,720),(578,720)],'#579084')
c.line([(641,0),(552,720)],INK,2)
for row in range(17):
    for col in range(18):
        if row+col<22:c.ell(1244-col*12,43+row*13,1.8,1.8,'#6b9c88')
c.track(55,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(54,95,'Debugging Theater',30,INK,'book')
edge(c,55,154,458,'#b6a688',1.25);c.label(57,212,'EPISODE 08',RUST,16)
c.text(49,256,'Please Click',69,INK,'book');c.text(44,342,'Once.',122,RUST,'italic')
edge(c,55,506,144,INK,3.45);c.text(54,569,'The one-dollar payment test',25,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);p=ease((t-.12)/.70)
    a=s.at(673+61*(1-p),185+21*(1-p));a.rect(8,11,480,292,'#214f4d',r=11)
    a.rect(0,0,480,292,'#edddaf',INK,2.1,10);a.rect(4,4,472,46,'#d5b579',r=7)
    a.track(24,18,'PAYMENT TERMINAL',14,INK,tracking=1.35)
    a.rect(145,73,193,18,'#2d4a4c',INK,1.3,3);a.line([(156,78),(327,78)],'#8eaaa2',1.4)
    depth=9-5*max(0,1-abs(t-1.06)*5.2)
    a.rect(60,130,364,93,'#17384e',INK,2.0,8);a.rect(60,124+depth,364,84,'#4b86a4',INK,2.0,8)
    a.text(242,146+depth,'Pay Now',43,CREAM,'serif','mt')
    for i in range(4):
        q=ease((t-(1.22+.16*i))/.57)
        if q>.01:paper_receipt(s,776+i*87+36*(1-q),468+52*q+i*8,138,77,i+1,.88)
    f=ease((t-.38)/.63);cursor(a,429-113*f,249-67*f,1.20)
    return im


END=grain(1280,720,'#f0e1bf',3136,1.75)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,138,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,93,'Debugging Theater',24,INK,'book');s.label(1134,83,'EP. 08',RUST,16)
s.text(51,236,'Please Click',63,INK,'book');s.text(45,318,'Once.',114,RUST,'italic');edge(s,55,469,146,INK,3.5)
s.rect(584,177,612,398,'#c4ac83',r=7);s.rect(576,169,612,398,'#fff6e3','#a89272',1.5,7)
s.rect(577,170,610,49,'#dfbf8d',r=6);s.track(601,187,'PAYMENT RUNBOOK',15,INK,tracking=2)
s.text(600,250,'Refund the extra payments',33,INK,'serif');edge(s,599,307,558)
for i,txt in enumerate(('Click once.','Take your hand off the mouse.','Wait for confirmation.')):
    y=341+56*i;s.ell(602,y-1,27,27,'#e1ebdc',TEAL,1);s.text(616,y+5,str(i+1),14,TEAL,'bold','mt');s.text(649,y,txt,24,INK,'book')


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        phase=ease((t-stamp)/.3);d=s.at(700,598-7*phase,1.035-.035*phase)
        d.rect(0,0,458,43,None,RUST,1.9,4);d.track(20,13,'REFUND STATUS: PROCESSING',16,RUST,tracking=1.45)
    return im
