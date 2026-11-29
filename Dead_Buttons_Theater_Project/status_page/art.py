"""Two status windows and a frozen outage memo for Status Page."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#28373a'
DARK='#203032'
PAPER='#f1e0c1'
CREAM='#fff4dc'
RUST='#a34d3b'
SALMON='#f6ad8e'
GOLD='#f0c681'
TEAL='#336c5b'
MINT='#e0ebd9'
BLUE='#476a7b'
RULE='#cbb99e'
CAST_COLORS={'Brain':'#f4ad94','Pinky':'#9bd9d0','Harry':'#f2c782','Kumar':'#c8d9b0'}


def edge(s,x,y,w,color=RULE,weight=1):s.line([(x,y),(x+w,y)],color,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.78),(x+w,y)],ink,weight)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,text,fg,12)


def spinner(s,x,y,t,r=15,color=TEAL,track='#afc2b0'):
    a=(t*280)%360;s.ell(x-r,y-r,2*r,2*r,None,track,2.0)
    s.arc(x-r,y-r,2*r,2*r,a,a+106,color,3.1)


COVER=grain(1280,720,'#efe0bf',17155,1.96)
c=Surface(COVER);c.poly([(644,0),(1280,0),(1280,720),(553,720)],'#516d63')
c.poly([(672,0),(698,0),(607,720),(582,720)],'#708a78');c.line([(643,0),(553,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,42+i*13,1.8,1.8,'#87a08b')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,96,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b5a384',1.24)
c.label(56,212,'EPISODE 15',RUST,16);c.text(49,254,'Status',86,INK,'book');c.text(43,345,'Page.',119,RUST,'italic')
edge(c,55,505,146,INK,3.45);c.text(54,572,'The outage notification',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.12)/.67)
    a=s.at(663+54*(1-q),158+28*(1-q));a.poly([(28,69),(464,19),(494,386),(54,430)],'#c7ad87',INK,1.45)
    a.rect(39,63,477,358,'#3c5850',r=9);a.rect(26,50,477,358,'#f8e9c6',INK,1.9,8)
    a.rect(27,51,475,47,'#dfc18e',r=6);a.track(49,68,'PAYMENTS STATUS',14,INK,tracking=1.65)
    a.rect(47,124,434,106,'#e4ecd7','#b7c2a8',1.3,5);a.ell(64,150,51,51,'#cfdfc9',TEAL,1.4)
    check(a,77,163,25,TEAL,3.3);a.label(135,151,'LOCAL PREVIEW',TEAL,12);a.text(134,178,'Operational',28,INK,'serif')
    a.rect(47,249,434,111,'#ebe7d8','#c4b99d',1.3,5);spinner(a,90,303,t,22,RUST,'#cbbba0')
    a.label(135,274,'LIVE STATUS',RUST,12);a.text(134,304,'Checking…',29,INK,'serif')
    p=ease((t-.81)/.76);cursor(a,431-53*p,295+24*p,.96)
    return im


END=grain(1280,720,'#efe1be',3536,1.82)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1134,84,'EP. 15',RUST,16)
s.text(49,231,'Status',70,INK,'book');s.text(44,316,'Page.',106,RUST,'italic');edge(s,55,472,146,INK,3.45)
s.rect(585,179,614,408,'#c5ad83',r=7);s.rect(578,170,614,408,'#fff5df','#aa9274',1.45,7)
s.rect(579,171,612,50,'#dec296',r=6);s.track(602,191,'PAYMENTS OUTAGE UPDATE',15,INK,tracking=1.68)
s.label(604,252,'LIVE STATUS CHECK',RUST,13);edge(s,603,355,560)
s.label(604,388,'OUTAGE EMAIL',TEAL,13);s.text(602,420,'Waiting for confirmation',27,INK,'book')
s.rect(949,495,213,45,'#e3dfd0','#c6bba4',1.1,5);padlock(s,965,510,'#a29682');s.text(1059,508,'Send update',18,'#928779','bold','mt')


def closing(t,saved):
    im=END.copy();s=Surface(im)
    spinner(s,1117,304,t,20,RUST,'#cdbca2');s.text(603,284,'Checking…',37,INK,'serif')
    if t>=saved:s.text(604,508,'Draft saved',18,TEAL,'bold')
    return im
