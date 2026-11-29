"""Illustrated office exterior and the title cards for The Parking Lot."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#2f3747'
DARK='#283043'
PAPER='#f1e0bf'
CREAM='#fff4dc'
RUST='#a44e3a'
SALMON='#f5aa91'
GOLD='#f0c680'
TEAL='#366c58'
MINT='#e0ebd9'
BLUE='#4e6e8a'
RULE='#cdbba1'
CAST_COLORS={'Brain':'#f5ad93','Pinky':'#9ed8d1','Harry':'#f2c785','Kumar':'#c8dab3'}


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.78),(x+w,y)],ink,weight)


def chip(s,x,y,label,bg,fg):
    w=s.tw(label,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,label,fg,12)


def bars(s,x,y,ink=TEAL):
    for i in range(4):s.rect(x+i*7,y+19-(i+1)*4.4,4,(i+1)*4.4,ink,r=1)


def car(s,x,y,scale,color):
    a=s.at(x,y,scale);a.ell(18,39,125,18,'#4b4f54')
    a.poly([(4,23),(23,19),(44,4),(88,4),(111,20),(135,23),(146,31),(144,43),(4,43)],color,INK,1.8)
    a.poly([(50,8),(84,8),(104,20),(34,20)],'#e0dfc7',INK,1.45);a.line([(70,8),(70,20)],INK,1.15)
    for xx in (23,112):a.ell(xx,35,24,24,INK);a.ell(xx+6,41,12,12,'#b4a99c')
    a.rect(135,30,9,6,'#f2d7a2',r=1)


def lot(s,x,y,scale=1,pin=0):
    a=s.at(x,y,scale)
    a.rect(0,0,506,333,'#e4dbc2',INK,1.75,8);a.ell(385,26,70,70,'#dcba7c')
    a.poly([(1,221),(205,191),(505,224),(505,330),(1,330)],'#9d9990')
    a.poly([(1,217),(195,182),(504,207),(504,229),(206,207),(1,237)],'#c4ba98')
    for i in range(5):a.line([(64+87*i,329),(123+87*i,243)],'#e7d9b2',2.7)
    a.poly([(40,87),(369,87),(442,126),(443,222),(369,199),(40,199)],'#c69069',INK,1.8)
    a.poly([(368,88),(442,126),(442,222),(368,199)],'#947d75',INK,1.65)
    a.rect(34,77,342,19,'#766d76',INK,1.55,2)
    a.rect(56,112,299,46,'#557781',INK,1.55,2)
    for xx in range(76,351,36):a.line([(xx,113),(xx,156)],'#b9c3b0',1.7)
    a.rect(225,160,72,39,'#526d72',INK,1.5,2);a.line([(260,163),(260,198)],'#c1c8b3',1.4)
    a.rect(203,153,113,9,'#e2bc84',INK,1.25,2);a.label(61,175,'PAYMENTS OFFICE',INK,12)
    car(a,61,242,.76,'#b76a4d');car(a,326,251,.88,'#6d9691')
    a.line([(293,306),(293,222)],INK,3.1);a.rect(272,210,42,49,'#3e6a65',INK,1.6,4);a.text(293,220,'P',22,CREAM,'bold','mt')
    if pin>0:
        a.rect(290,45+8*(1-pin),190,37,'#3f6662',r=5);bars(a,303,54+8*(1-pin),CREAM);a.text(341,55+8*(1-pin),'Mobile data',16,CREAM,'bold')
    return a


COVER=grain(1280,720,'#efe0bf',15829,1.98)
c=Surface(COVER);c.poly([(648,0),(1280,0),(1280,720),(554,720)],'#5e6c85')
c.poly([(675,0),(700,0),(610,720),(585,720)],'#788aa0');c.line([(648,0),(554,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,43+i*13,1.8,1.8,'#8c9bab')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,95,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,210,'EPISODE 19',RUST,16);c.text(50,257,'The',80,INK,'book');c.text(45,347,'Parking Lot.',79,RUST,'italic')
edge(c,55,505,146,INK,3.45);c.text(54,572,'The office Wi-Fi test',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);p=ease((t-.13)/.67);a=s.at(666+45*(1-p),171+24*(1-p))
    a.poly([(24,70),(463,20),(487,356),(46,405)],'#d0b286',INK,1.45)
    a.rect(13,43,505,333,'#45516d',r=8)
    lot(a,0,31,1,ease((t-.84)/.48))
    return im


END=grain(1280,720,'#efe1bf',19558,1.83)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,95,'Debugging Theater',24,INK,'book');s.label(1134,83,'EP. 19',RUST,16)
s.text(49,232,'The',72,INK,'book');s.text(44,321,'Parking Lot.',72,RUST,'italic');edge(s,55,473,145,INK,3.45)
s.rect(586,180,614,409,'#c4ad85',r=7);s.rect(577,171,614,409,'#fff5df','#a89175',1.5,7)
s.rect(578,172,612,50,'#dfc295',r=6);s.track(601,191,'SUPPORTED ENVIRONMENTS',15,INK,tracking=1.6)
for i,k in enumerate(('Production','Staging','Parking lot')):
    y=251+i*83;s.text(603,y+13,k,29,TEAL if i==2 else INK,'serif');edge(s,602,y+62,560)
s.text(605,523,'Connection used: Mobile data',18,'#586e68','book')


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.25);a=s.at(786,613-7*q,1.035-.035*q)
        a.rect(0,0,377,43,None,RUST,1.9,4);a.track(25,13,'TEST PLAN UPDATED',16,RUST,tracking=1.6)
    return im
