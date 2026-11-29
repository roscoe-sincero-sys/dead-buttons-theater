"""Illustrated form stationery for Required Field."""
import math
import sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface, SIZE, px, ease, grain, cursor, padlock

INK='#30293a'
DARK='#251f2e'
BERRY='#944b59'
RUST='#a94a3a'
PAPER='#f0e0bd'
CREAM='#fff4df'
SALMON='#f4aa88'
GOLD='#f0c781'
TEAL='#296955'
MINT='#dfeadc'
BLUE='#365f91'
RULE='#c9b8a1'
CAST_COLORS={'Brain':'#f4ab90','Pinky':'#9cd7ce','Harry':'#f3ca7c','Kumar':'#c6d9aa'}


def star(s,x,y,r,ink=RUST,weight=4):
    for i in range(3):
        angle=math.pi/6+i*math.pi/3
        a=r*math.cos(angle);b=r*math.sin(angle)
        s.line([(x-a,y-b),(x+a,y+b)],ink,weight)


def check(s,x,y,span,ink=TEAL,weight=3):
    s.line([(x,y+.48*span),(x+.33*span,y+.79*span),(x+span,y)],ink,weight)


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def pill(s,x,y,word,bg,fg):
    width=s.tw(word,12,'monob')+24
    s.rect(x,y,width,26,bg,r=4);s.label(x+12,y+8,word,fg,12)


COVER=grain(1280,720,'#f1e0bf',7437,1.95)
c=Surface(COVER)
c.poly([(646,0),(1280,0),(1280,720),(555,720)],'#82485a')
c.poly([(674,0),(699,0),(607,720),(582,720)],'#a06673')
c.line([(645,0),(554,720)],'#563748',2)
for row in range(17):
    for col in range(17):
        if row+col<22:c.ell(1245-col*12,42+row*13,1.7,1.7,'#b67983')
c.track(55,61,'DEAD BUTTONS',18,INK,tracking=2.3);c.text(54,95,'Debugging Theater',30,INK,'book')
edge(c,55,154,460,'#baa687',1.25);c.label(57,211,'EPISODE 07',BERRY,16)
c.text(50,259,'Required',83,INK,'book');c.text(44,350,'Field.',122,RUST,'italic')
edge(c,55,508,145,INK,3.5);c.text(54,573,'The payment problem form',25,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);move=ease((t-.11)/.66)
    c=s.at(665+56*(1-move),163+33*(1-move))
    c.poly([(17,39),(464,9),(491,360),(44,390)],'#d0a983',INK,1.4)
    c.rect(34,54,473,333,'#60374a',r=7);c.rect(25,43,473,333,'#fff0d0',INK,1.9,7)
    c.rect(26,44,471,47,'#ddbc8f',r=6);c.label(47,61,'PAYMENT PROBLEM',INK,14)
    c.text(48,120,'Receipt number',30,INK,'serif')
    q=ease((t-.72)/.31);star(c,276,132,6.8+6*q,RUST,3.6)
    c.rect(47,173,428,58,'#fcf5e1','#b57d78',1.5,4);c.label(63,198,'ENTER RECEIPT NUMBER','#8d7b76',12)
    c.rect(325,268,148,53,'#ede5d9','#c2b9ad',1.05,5);c.text(399,284,'Submit',20,'#847b76','bold','mt')
    advance=ease((t-.96)/.81);x=213+177*advance;y=330-30*advance;cursor(c,x,y,1.15)
    if 1.77<t<2.22:
        age=t-1.77;r=6+52*age;c.ell(x-r,y-r,r*2,r*2,None,RUST,2)
    c.text(47,290,'* Required',16,RUST,'bold');return im


END=grain(1280,720,'#eedec0',2736,1.9)
s=Surface(END)
s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,93,'Debugging Theater',24,INK,'book');s.label(1135,84,'EP. 07',RUST,16)
s.text(50,234,'Required',75,INK,'book');s.text(45,320,'Field.',114,RUST,'italic');edge(s,55,474,142,INK,3.4)
s.rect(588,181,615,385,'#c4ad87',r=7);s.rect(579,172,615,385,'#fff6e1','#a58d75',1.5,7)
s.rect(580,173,613,49,'#ddbe92',r=6);s.track(599,190,'HARRY’S MEETING MINUTES',14,INK,tracking=1.5)
s.text(603,252,'Unable to reproduce',35,INK,'serif');star(s,986,265,8,RUST,2.6);edge(s,603,311,566)
for y,label in ((345,'The bug'),(425,'The report')):
    s.rect(608,y,24,24,None,'#877d74',1.75,3);s.text(652,y-2,label,28,INK,'book')


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.2);d=s.at(780,509-23*q,1.04-.04*q)
        d.rect(0,0,368,43,None,RUST,2,3);d.rect(4,4,360,35,None,RUST,.9,2)
        d.track(37,13,'REQUIRED FIELD',18,RUST,tracking=1.65)
    else:
        p=ease((t-.31)/.59);q=ease((t-.75)/.31)
        cursor(s,746-129*p,395-34*p+76*q,.95)
    return im
