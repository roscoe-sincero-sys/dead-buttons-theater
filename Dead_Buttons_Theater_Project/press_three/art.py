"""An illustrated telephone and the schedule for Press Three."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#302f43'
DARK='#27263a'
PAPER='#f0e0c0'
CREAM='#fff3da'
RUST='#a35241'
SALMON='#f5ad91'
GOLD='#efc786'
TEAL='#356a5d'
MINT='#e0ecda'
BLUE='#536587'
RULE='#cdbba1'
CAST_COLORS={'Brain':'#f5ad91','Pinky':'#a0d6ce','Harry':'#f3c785','Kumar':'#c6d9b1','Menu':'#ced0e8'}


def edge(s,x,y,w,color=RULE,weight=1):s.line([(x,y),(x+w,y)],color,weight)


def check(s,x,y,w,color=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.33,y+w*.78),(x+w,y)],color,weight)


def pill(s,x,y,word,bg,fg):
    w=s.tw(word,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+12,y+8,word,fg,12)


def handset(s,x,y,scale=1,color=TEAL):
    d=s.at(x,y,scale)
    d.poly([(0,10),(6,4),(15,7),(18,15),(14,22),(23,31),(31,28),(38,32),(40,40),(35,45),(25,43),(16,38),(8,30),(3,21)],color)


def telephone(s,x,y,active,ringing):
    c=s.at(x,y)
    c.poly([(14,118),(74,90),(424,90),(477,119),(469,326),(21,326)],'#574968',INK,2)
    c.rect(31,111,429,200,'#ca8860',INK,2,14);c.rect(44,125,401,172,'#e0a779','#764d48',1.2,11)
    c.poly([(12,87),(25,53),(55,32),(93,29),(135,47),(351,47),(391,29),(430,31),(453,48),(475,83),(470,100),(426,111),(400,101),(387,82),(91,82),(77,101),(54,109),(19,104)],'#9d573f',INK,2.1)
    c.line([(44,52),(84,43),(131,60),(351,60),(398,44),(428,48)],'#c68260',2)
    c.track(85,144,'PAYMENTS LINE',14,INK,tracking=1.6)
    for i in range(3):
        a=78+i*109;y=190;chosen=i+1==active
        c.rect(a+2,y+5,95,71,'#a56d56',r=6);c.rect(a,y+3*chosen,95,69,'#d1dfcb' if chosen else '#f5e4c2',INK,1.65,6)
        c.text(a+48,y+14+3*chosen,str(i+1),35,TEAL if chosen else INK,'serif','mt')
    if ringing>.01:
        c.arc(453,28,53,69,282,79,'#fbdb9e',3.4);c.arc(463,20,62,85,282,78,'#fbdb9e',3.1)


COVER=grain(1280,720,'#efe0bf',3187,1.98)
c=Surface(COVER);c.poly([(643,0),(1280,0),(1280,720),(554,720)],'#65577b')
c.poly([(671,0),(696,0),(610,720),(583,720)],'#7e6c92');c.line([(643,0),(554,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,42+i*13,1.75,1.75,'#8c7b9d')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,96,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,213,'EPISODE 12',RUST,16);c.text(50,253,'Press',91,INK,'book');c.text(44,342,'Three.',120,RUST,'italic')
edge(c,55,506,146,INK,3.45);c.text(54,572,'For a supervisor',27,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.13)/.69)
    active=1 if t<.91 else 2 if t<1.31 else 3
    telephone(s,689+49*(1-q),176+35*(1-q),active,1 if 1.38<t<1.73 or 1.90<t<2.13 else 0)
    s.line([(786,495),(787,517),(815,534),(899,534),(918,552),(914,572),(898,582),(814,582)],'#58455c',3.5)
    return im


END=grain(1280,720,'#efe1bf',8573,1.82)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1140,83,'EP. 12',RUST,16)
s.text(51,231,'Press',77,INK,'book');s.text(45,314,'Three.',106,RUST,'italic');edge(s,55,474,146,INK,3.45)
s.rect(586,181,613,390,'#c4ad84',r=7);s.rect(577,171,613,390,'#fff5e0','#ab9274',1.5,7)
s.rect(578,172,611,49,'#dec196',r=6);s.track(600,189,'PAYMENTS COVERAGE SCHEDULE',14,INK,tracking=1.64)
s.text(603,248,'12:00 PM – 1:00 PM',34,INK,'serif');edge(s,603,305,560)
s.label(606,337,'COVERAGE',RUST,13);s.text(604,369,'Phone menu',30,INK,'book');edge(s,603,424,560)
s.label(606,449,'RINGS AT',TEAL,13);s.text(604,480,'Pinky’s desk',30,INK,'book')


def closing(t,ring):
    im=END.copy();s=Surface(im);age=t-ring
    if 0<=age<.90:
        q=ease(age/.22);d=s.at(1035,458,1.04-.04*q)
        d.ell(2,1,72,72,'#e5eadb',TEAL,1.35);handset(d,17,13,.97,TEAL)
        if age<.46:d.arc(59,2,29,43,268,69,TEAL,2.1)
    return im
