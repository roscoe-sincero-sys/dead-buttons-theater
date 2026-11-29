"""Illustrated handoff paperwork and the Friday calendar card."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#2c3540'
DARK='#242f38'
PAPER='#f1e0c0'
CREAM='#fff4df'
RUST='#a24d40'
SALMON='#f5ad90'
GOLD='#f1c985'
TEAL='#336b5c'
MINT='#e0ead9'
BLUE='#4a6c8c'
RULE='#cbb9a1'
CAST_COLORS={'Brain':'#f6ad92','Pinky':'#9ed9d1','Harry':'#f2c783','Kumar':'#c8dab2'}


def edge(s,x,y,w,ink=RULE,weight=1):s.line([(x,y),(x+w,y)],ink,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.78),(x+w,y)],ink,weight)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+24;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,text,fg,12)


def folder(s,x,y,w,h):
    a=s.at(x,y);a.poly([(2,32),(23,9),(172,9),(193,31),(w,31),(w,h),(2,h)],'#bc9270',INK,1.9)
    a.rect(9,46,w-15,h-54,'#dfbb87','#99775e',1.2,7)
    return a


COVER=grain(1280,720,'#efe0c1',37051,1.98)
c=Surface(COVER);c.poly([(644,0),(1280,0),(1280,720),(553,720)],'#557687')
c.poly([(670,0),(699,0),(610,720),(584,720)],'#72909e');c.line([(643,0),(553,720)],INK,2)
for i in range(17):
    for j in range(18):
        if i+j<22:c.ell(1244-j*12,42+i*13,1.76,1.76,'#87a1a9')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,95,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,212,'EPISODE 17',RUST,16);c.text(51,256,'The',84,INK,'book');c.text(44,346,'Handoff.',108,RUST,'italic')
edge(c,55,506,146,INK,3.45);c.text(54,572,'Friday’s maintenance',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.14)/.65)
    a=s.at(672+47*(1-q),164+33*(1-q));a.rect(24,94,497,337,'#3d566a',r=9)
    folder(a,14,74,498,337)
    p=ease((t-.51)/.73);b=a.at(44,62-43*p)
    b.rect(6,7,427,347,'#b99e78',r=7);b.rect(0,0,427,347,'#faebca',INK,1.9,7)
    b.rect(1,1,425,48,'#dfc18e',r=6);b.track(19,17,'FRIDAY MAINTENANCE',14,INK,tracking=1.55)
    b.text(18,81,'Handoff notes',37,INK,'serif');edge(b,20,142,388)
    b.ell(21,171,41,41,'#d8e6ce',TEAL,1.15);check(b,32,183,19,TEAL,2.7);b.text(80,179,'Document access',22,INK,'book')
    b.ell(21,235,41,41,'#e8dfcb','#ae9f88',1.15);padlock(b,34,247,'#8e8271');b.text(80,243,'Owner access',22,INK,'book')
    f=ease((t-1.06)/.62);cursor(b,374-57*f,313-44*f,.93)
    return im


END=grain(1280,720,'#efe1bf',1671,1.83)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1134,84,'EP. 17',RUST,16)
s.text(49,231,'The',73,INK,'book');s.text(44,317,'Handoff.',99,RUST,'italic');edge(s,55,472,146,INK,3.45)
s.rect(585,178,615,416,'#c4ac83',r=7);s.rect(577,170,615,416,'#fff5df','#aa9275',1.5,7)
s.rect(578,171,613,49,'#dec295',r=6);s.track(602,189,'FRIDAY MAINTENANCE',15,INK,tracking=1.6)
s.text(603,246,'9:00–10:00 AM',35,INK,'serif');edge(s,603,305,562)
for i,(k,v,color) in enumerate([('Owner','Brain · Out of office',RUST),('Backup','None assigned',RUST),('Handoff document','Access approved',TEAL)]):
    y=336+64*i;s.text(603,y,k,21,INK,'book');s.text(1163,y,v,20,color,'bold','rt');edge(s,604,y+39,558)


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.25);a=s.at(725,616-7*q,1.035-.035*q)
        a.rect(0,0,438,42,None,RUST,1.9,4);a.track(23,12,'FRIDAY IS STILL ON THE CALENDAR',14,RUST,tracking=1.1)
    return im
