"""Illustrated stationery and the two title cards for Off the Record."""
import math, sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#252d43'
DARK='#20263a'
SLATE='#465674'
PAPER='#f1e1c1'
CREAM='#fff4df'
RUST='#a74a40'
SALMON='#f4ad95'
GOLD='#efc47d'
TEAL='#356b59'
MINT='#e1ecdc'
RULE='#cdbca2'
CAST_COLORS={'Brain':'#f5ad92','Pinky':'#9dd8d1','Harry':'#f1c98a','Kumar':'#c8dcb6'}


def edge(s,x,y,w,color=RULE,weight=1):s.line([(x,y),(x+w,y)],color,weight)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+25;s.rect(x,y,w,26,bg,r=5);s.label(x+12,y+8,text,fg,12)


def check(s,x,y,w,fg=TEAL,weight=3):s.line([(x,y+.46*w),(x+.34*w,y+.79*w),(x+w,y)],fg,weight)


def pen(s,x,y,length,angle):
    rad=math.radians(angle)
    def r(a,b):return (x+a*math.cos(rad)-b*math.sin(rad),y+a*math.sin(rad)+b*math.cos(rad))
    s.poly([r(0,0),r(25,-8),r(length-9,-8),r(length,0),r(length-9,8),r(25,8)],'#30405d',INK,1.25)
    s.poly([r(0,0),r(25,-8),r(25,8)],'#c6a577',INK,1.0);s.poly([r(0,0),r(8,-2.5),r(8,2.5)],INK)
    s.line([r(30,-4),r(length-14,-4)],'#7986a1',1.8)
    for k in (length-43,length-28):s.line([r(k,-7),r(k,7)],'#d6b884',1.8)


COVER=grain(1280,720,'#efdfbc',957,2.0)
c=Surface(COVER)
c.poly([(643,0),(1280,0),(1280,720),(556,720)],'#495576')
c.poly([(672,0),(699,0),(612,720),(585,720)],'#667799')
c.line([(643,0),(556,720)],INK,2)
for row in range(17):
    for col in range(18):
        if row+col<=22:c.ell(1242-col*12,43+row*13,1.8,1.8,'#7283a0')
c.track(55,61,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(54,94,'Debugging Theater',30,INK,'book')
edge(c,55,154,460,'#b5a486',1.25);c.label(56,211,'EPISODE 09',RUST,16)
c.text(53,256,'Off the',78,INK,'book');c.text(46,344,'Record.',112,RUST,'italic')
edge(c,55,508,145,INK,3.45);c.text(54,571,'The refund review',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);p=ease((t-.10)/.70)
    a=s.at(680+56*(1-p),164+21*(1-p))
    a.poly([(12,51),(441,16),(475,365),(45,398)],'#c5ad89',INK,1.5)
    a.rect(36,61,472,344,'#35435e',r=7);a.rect(25,49,470,345,'#f6e6c6',INK,2,7)
    a.rect(26,50,468,45,'#d8ba88',r=6);a.track(46,65,'INCIDENT REVIEW',14,INK,tracking=2)
    a.rect(53,121,412,105,'#354561',INK,1.6,8)
    a.ell(79,149,46,46,'#b95649','#efb993',1.6);a.text(143,150,'Recording',35,CREAM,'serif')
    for i in range(50):
        x=77+i*7.9;h=4+22*abs(math.sin(i*.71+t*3.1)*math.cos(i*.24));a.line([(x,273-h),(x,273+h)],'#869b9c',1.6)
    q=ease((t-.71)/.91);pen(a,172+114*q,363-24*q,173,-16)
    return im


END=grain(1280,720,'#efe1c0',2709,1.8)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,138,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,93,'Debugging Theater',24,INK,'book');s.label(1134,83,'EP. 09',RUST,16)
s.text(50,231,'Off the',69,INK,'book');s.text(45,314,'Record.',104,RUST,'italic');edge(s,55,469,148,INK,3.5)
s.rect(586,177,612,407,'#c4ad84',r=7);s.rect(577,169,612,407,'#fff4dd','#ab9274',1.5,7)
s.rect(578,170,610,50,'#dec397',r=6);s.track(601,188,'HARRY’S MEETING MINUTES',15,INK,tracking=1.65)
s.label(607,249,'RECORDING','#6a645b',13);s.text(606,278,'Off',30,INK,'serif');edge(s,602,326,559)
s.label(607,356,'CAUSE','#6a645b',13);s.text(606,388,'Pinky followed instructions.',30,INK,'book');edge(s,602,439,559)
s.label(607,471,'MINUTES','#6a645b',13)


def closing(t,mark):
    im=END.copy();s=Surface(im);q=ease((t-mark)/.68);y=514
    message='Still in progress.';s.text(606,y,message[:round(len(message)*q)],29,TEAL,'italic')
    if t>=mark and t<mark+.94:pen(s,611+220*q,y+24,140,-30)
    return im
