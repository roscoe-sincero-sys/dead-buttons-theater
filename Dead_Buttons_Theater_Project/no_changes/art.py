"""The single receipt and the Friday checklist for No Changes."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#293933'
DARK='#21302c'
PAPER='#f1e0c1'
CREAM='#fff4dd'
RUST='#a4503c'
SALMON='#f5ac90'
GOLD='#f0c784'
TEAL='#306c54'
MINT='#e0ead8'
BLUE='#486f89'
RULE='#cbb9a0'
CAST_COLORS={'Brain':'#f5ad93','Pinky':'#9ed8d0','Harry':'#f2c785','Kumar':'#c8d9b1'}


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.78),(x+w,y)],ink,weight)


def chip(s,x,y,label,bg,fg):
    w=s.tw(label,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,label,fg,12)


def spinner(s,x,y,t,r=14):
    a=(t*278)%360;s.ell(x-r,y-r,2*r,2*r,None,'#abc0ad',1.8);s.arc(x-r,y-r,2*r,2*r,a,a+111,TEAL,2.9)


def receipt(s,x,y,w,h,scale=1):
    c=s.at(x,y,scale);teeth=[(w-i*w/14,h-(6 if i%2 else 0)) for i in range(15)]
    c.poly([(0,0),(w,0),(w,h),*teeth,(0,h)],'#fff1d1','#9f8868',1.35)
    c.track(16,15,'TEST RECEIPT',12,TEAL,tracking=1.4);edge(c,16,43,w-31)
    c.label(16,60,'TEST-1042',RUST,12);c.text(w-15,63,'$1.00',30,INK,'serif','rt')
    c.text(17,105,'One payment accepted',17,TEAL,'book');edge(c,16,h-25,w-33)
    return c


COVER=grain(1280,720,'#efe0c0',20131,1.98)
c=Surface(COVER);c.poly([(646,0),(1280,0),(1280,720),(553,720)],'#59715e')
c.poly([(672,0),(698,0),(608,720),(582,720)],'#79937a');c.line([(646,0),(553,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,42+i*13,1.8,1.8,'#89a084')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,95,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,212,'EPISODE 18',RUST,16);c.text(50,252,'No',91,INK,'book');c.text(43,343,'Changes.',105,RUST,'italic')
edge(c,55,507,147,INK,3.45);c.text(54,571,'Friday’s payment test',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);p=ease((t-.12)/.66);a=s.at(665+50*(1-p),166+28*(1-p))
    a.poly([(24,57),(470,17),(495,347),(49,390)],'#c9af85',INK,1.4)
    a.rect(37,67,478,325,'#455a49',r=8);a.rect(25,54,478,325,'#f8e8c3',INK,1.85,8)
    a.rect(26,55,476,48,'#dfbf88',r=6);a.track(49,72,'FRIDAY MAINTENANCE',14,INK,tracking=1.65)
    a.text(48,132,'Start maintenance',29,INK,'serif')
    a.rect(50,191,404,61,'#e8e2d0','#c1b5a1',1.25,5);padlock(a,68,214,'#968975');a.text(110,217,'Owner only',18,'#8a7e6e','bold')
    q=ease((t-.83)/.58)
    if q>.01:receipt(a,221-26*(1-q),260+55*(1-q),238,145,.93)
    return im


END=grain(1280,720,'#efe1bf',5428,1.83)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,95,'Debugging Theater',24,INK,'book');s.label(1135,83,'EP. 18',RUST,16)
s.text(50,229,'No',79,INK,'book');s.text(44,315,'Changes.',96,RUST,'italic');edge(s,55,473,146,INK,3.45)
s.rect(586,181,614,396,'#c4ad85',r=7);s.rect(577,171,614,396,'#fff5de','#a79175',1.5,7)
s.rect(578,172,612,50,'#dec296',r=6);s.track(601,190,'FRIDAY TEST LOG',15,INK,tracking=1.58)
for i,(row_label,value,col) in enumerate([('Maintenance actions','0',INK),('Customer test payments','1',TEAL),('Receipts','1',TEAL)]):
    y=246+87*i;s.text(602,y+17,row_label,22,INK,'book');s.text(1162,y+9,value,33,col,'serif','rt');edge(s,604,y+62,558)


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.25);a=s.at(745,605-7*q,1.035-.035*q)
        a.rect(0,0,417,43,None,TEAL,1.9,4);a.track(24,13,'REPEAT NEXT FRIDAY',17,TEAL,tracking=1.58)
    return im
