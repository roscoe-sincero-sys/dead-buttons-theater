"""The alarm clock, calendar art, and title cards for Planned Maintenance."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#373330'
DARK='#2e2c2a'
PAPER='#f1e0bf'
CREAM='#fff4dd'
RUST='#a04e3c'
SALMON='#f5ab91'
GOLD='#f0c782'
TEAL='#356b59'
MINT='#dfe9d7'
BLUE='#4a697f'
RULE='#cdbba1'
CAST_COLORS={'Brain':'#f5ad93','Pinky':'#9ed8d1','Harry':'#f2c781','Kumar':'#c6d8b0'}


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.79),(x+w,y)],ink,weight)


def chip(s,x,y,word,bg,fg):
    w=s.tw(word,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,word,fg,12)


def clock(s,x,y,r,hr,minute,seconds=0):
    s.ell(x-r,y-r,2*r,2*r,'#fcf0d5',INK,2.4)
    s.ell(x-r*.88,y-r*.88,1.76*r,1.76*r,None,'#c2a881',1.15)
    for i in range(12):
        a=i*math.pi/6;q=.67 if i%3==0 else .75
        s.line([(x+q*r*math.sin(a),y-q*r*math.cos(a)),(x+.85*r*math.sin(a),y-.85*r*math.cos(a))],INK,2.05 if i%3==0 else 1.3)
    for angle,length,ink,weight in [((hr+minute/60)*math.pi/6,.47,INK,4.1),(minute*math.pi/30,.67,INK,3.0),(seconds*math.pi/30,.80,RUST,1.9)]:
        s.line([(x,y),(x+r*length*math.sin(angle),y-r*length*math.cos(angle))],ink,weight)
    s.ell(x-3,y-3,6,6,RUST)


COVER=grain(1280,720,'#efe0c0',5761,1.96)
c=Surface(COVER);c.poly([(648,0),(1280,0),(1280,720),(554,720)],'#aa874e')
c.poly([(674,0),(700,0),(611,720),(585,720)],'#bea16b');c.line([(648,0),(554,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1243-j*12,42+i*13,1.8,1.8,'#c8ad7a')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,95,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b5a384',1.25)
c.label(56,212,'EPISODE 16',RUST,16);c.text(49,255,'Planned',84,INK,'book');c.text(43,356,'Maintenance.',70,RUST,'italic')
edge(c,55,505,146,INK,3.45);c.text(54,572,'The missing hour',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.11)/.68)
    a=s.at(666+52*(1-q),162+28*(1-q))
    a.poly([(26,69),(464,18),(495,367),(48,418)],'#d1b681',INK,1.45)
    a.rect(40,64,478,349,'#826d49',r=7);a.rect(25,49,478,349,'#f8e7bf',INK,1.9,8)
    a.rect(26,50,476,49,'#d9b879',r=6);a.track(47,67,'PAYMENTS CALENDAR',14,INK,tracking=1.6)
    a.line([(48,132),(475,132)],'#bda071',1.35)
    a.text(51,158,'Maintenance',29,INK,'serif');a.text(51,209,'9:00 – 10:00',28,RUST,'serif')
    edge(a,51,271,201,'#baa17a');a.label(52,297,'REPEAT WEEKLY',TEAL,12)
    clock(a,359,238,91,10,6,t*18)
    p=ease((t-.83)/.65);cursor(a,291-73*p,359-47*p,.94)
    if t>=1.58:
        a.rect(52,321,25,25,'#dce6ce',TEAL,1.2,3);check(a,58,327,13,TEAL,1.9)
    return im


END=grain(1280,720,'#efe1bf',16602,1.83)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1133,83,'EP. 16',RUST,16)
s.text(49,231,'Planned',70,INK,'book');s.text(43,320,'Maintenance.',63,RUST,'italic');edge(s,55,471,146,INK,3.45)
s.rect(586,182,613,400,'#c4ad84',r=7);s.rect(577,172,613,400,'#fff5e0','#a99175',1.5,7)
s.rect(578,173,611,49,'#dfc295',r=6);s.track(601,190,'PAYMENTS CALENDAR',15,INK,tracking=1.6)
s.label(605,255,'TODAY',RUST,13);s.text(603,284,'60 minutes of downtime',28,INK,'book');edge(s,604,350,557)
s.label(605,380,'TOMORROW, 9:00–10:00 AM',TEAL,13);s.text(603,411,'Planned maintenance',31,INK,'serif');edge(s,603,479,557)


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.24);a=s.at(672,502+7*(1-q),1.035-.035*q)
        a.rect(0,0,447,42,None,RUST,1.9,4);a.track(24,12,'REPEATS EVERY WEEK',17,RUST,tracking=1.6)
    return im
