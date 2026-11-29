"""Illustrated survey card and the final report for Your Feedback Matters."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#2d3446'
DARK='#202b3e'
PAPER='#f1e0bf'
CREAM='#fff4dd'
RUST='#a35042'
SALMON='#f5ac90'
GOLD='#f0c984'
TEAL='#2c6b60'
MINT='#e0ecdb'
BLUE='#476b8b'
RULE='#cbb9a0'
CAST_COLORS={'Brain':'#f5ad93','Pinky':'#9dd9d1','Harry':'#f3c784','Kumar':'#c9dab2','Menu':'#cdd9eb'}


def edge(s,x,y,w,color=RULE,weight=1):s.line([(x,y),(x+w,y)],color,weight)


def check(s,x,y,w,color=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.78),(x+w,y)],color,weight)


def pill(s,x,y,word,bg,fg):
    w=s.tw(word,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,word,fg,12)


def receiver(s,x,y,scale=1,color=TEAL):
    a=s.at(x,y,scale)
    a.poly([(0,10),(6,4),(15,7),(18,15),(14,22),(23,31),(31,28),(38,32),(40,40),(35,45),(25,43),(16,38),(8,30),(3,21)],color)


def waves(s,x,y,t,color=TEAL,height=13):
    for i in range(23):
        h=3+height*abs(math.sin(i*.56+t*5.2)*math.cos(i*.18-t*2))
        s.line([(x+i*5.9,y-h),(x+i*5.9,y+h)],color,1.5)


COVER=grain(1280,720,'#efe1c1',6422,1.94)
c=Surface(COVER);c.poly([(650,0),(1280,0),(1280,720),(553,720)],'#4b6880')
c.poly([(677,0),(703,0),(611,720),(583,720)],'#668799');c.line([(650,0),(553,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,42+i*13,1.8,1.8,'#7995a1')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,96,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,207,'EPISODE 13',RUST,16);c.text(51,244,'Your',70,INK,'book');c.text(50,320,'Feedback',73,INK,'book');c.text(47,400,'Matters.',91,RUST,'italic')
edge(c,55,527,146,INK,3.45);c.text(54,578,'The payments line survey',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.11)/.68)
    a=s.at(666+52*(1-q),174+28*(1-q));a.poly([(25,64),(472,20),(495,337),(46,383)],'#beaf94',INK,1.55)
    a.rect(36,55,474,318,'#365164',r=8);a.rect(25,42,474,318,'#f8e8c6',INK,1.95,8)
    a.rect(26,43,472,48,'#ddbd88',r=6);a.track(48,60,'PAYMENTS LINE SURVEY',14,INK,tracking=1.5)
    a.text(47,118,'Did we solve it?',35,INK,'serif');receiver(a,414,111,.74,TEAL)
    for i,word in enumerate(('Yes','No')):
        x=47+i*223;active=(i==0 and t<1.18 or i==1 and t>=1.18)
        a.rect(x+3,198,190,69,'#bca687',r=6);a.rect(x,194+2*active,190,69,'#dce7d2' if active else '#f8eed9',INK,1.4,6)
        a.text(x+26,212,str(i+1),28,TEAL if active else INK,'serif');a.text(x+84,217,word,22,INK,'bold')
    waves(a,49,314,t,'#7b9786',11)
    p=ease((t-.87)/.74);cursor(a,174+224*p,254,.94)
    return im


END=grain(1280,720,'#efe0bf',7110,1.82)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1136,83,'EP. 13',RUST,16)
s.text(52,229,'Your',63,INK,'book');s.text(50,300,'Feedback',65,INK,'book');s.text(43,371,'Matters.',84,RUST,'italic');edge(s,55,494,147,INK,3.4)
s.rect(586,181,613,383,'#c4ad84',r=7);s.rect(577,171,613,383,'#fff5df','#a89175',1.55,7)
s.rect(578,172,611,49,'#dec295',r=6);s.track(600,190,'PAYMENTS LINE SURVEY REPORT',14,INK,tracking=1.55)
s.text(602,246,'100% Yes',50,TEAL,'serif');s.text(605,318,'1 response recorded',21,INK,'book');edge(s,603,367,559)
s.text(605,405,'Recorded Yes',20,INK,'book');s.text(1155,403,'1',22,TEAL,'bold','rt')
s.text(605,469,'Recorded No',20,INK,'book');s.text(1155,467,'0',22,RUST,'bold','rt')


def closing(t,loop):
    im=END.copy();s=Surface(im);q=ease((t-loop)/.24)
    if q>.02:
        a=s.at(702,603-9*q);a.rect(0,0,460,47,'#3b5866',r=5);receiver(a,15,8,.65,CREAM)
        a.text(54,15,'Kumar’s call: still on hold',18,CREAM,'bold');waves(a,309,23,t,'#d2dfd1',9)
    return im
