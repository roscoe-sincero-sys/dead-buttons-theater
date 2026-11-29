"""A pair of illustrated test slips and the release note for All Tests Passed."""
import math, sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#252f36'
DARK='#1e282e'
PAPER='#f1e0bd'
CREAM='#fff4dc'
RUST='#9f493b'
SALMON='#f4af90'
GOLD='#f0c680'
TEAL='#276751'
MINT='#e4ecd8'
BLUE='#3c677b'
RULE='#cbb89d'
CAST_COLORS={'Brain':'#f5ab90','Pinky':'#99d6cd','Harry':'#f1c77f','Kumar':'#c6d9b0'}


def edge(s,x,y,w,c=RULE,weight=1):s.line([(x,y),(x+w,y)],c,weight)


def check(s,x,y,w,c=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.33,y+w*.77),(x+w,y)],c,weight)


def cross(s,x,y,w,c=RUST,weight=3):
    s.line([(x,y),(x+w,y+w)],c,weight);s.line([(x+w,y),(x,y+w)],c,weight)


def pill(s,x,y,word,bg,fg):
    w=s.tw(word,12,'monob')+25;s.rect(x,y,w,26,bg,r=4);s.label(x+12,y+8,word,fg,12)


COVER=grain(1280,720,'#f0e1bf',137,2)
c=Surface(COVER)
c.poly([(650,0),(1280,0),(1280,720),(551,720)],'#697c58')
c.poly([(670,0),(698,0),(603,720),(577,720)],'#8b9871')
c.line([(649,0),(551,720)],INK,2)
for row in range(17):
    for col in range(18):
        if row+col<22:c.ell(1244-col*12,42+row*13,1.8,1.8,'#96a17b')
c.track(55,61,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(54,95,'Debugging Theater',30,INK,'book')
edge(c,55,154,463,'#b5a487',1.25);c.label(57,212,'EPISODE 10',RUST,16)
c.text(53,253,'All Tests',83,INK,'book');c.text(45,340,'Passed.',116,RUST,'italic')
edge(c,55,505,145,INK,3.5);c.text(54,573,'The duplicate-payment fix',25,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);p=ease((t-.10)/.66)
    a=s.at(673+53*(1-p),162+27*(1-p))
    a.poly([(23,44),(462,14),(483,365),(48,400)],'#dab989',INK,1.55)
    a.rect(37,64,473,348,'#465b47',r=7);a.rect(26,49,473,348,'#f9edcd',INK,1.9,7)
    a.rect(27,50,471,50,'#dfc18e',r=6);a.track(48,68,'AUTOMATED TEST RUN',14,INK,tracking=1.55)
    a.text(47,133,'Duplicate payments',31,INK,'serif');edge(a,48,191,417)
    a.rect(47,217,417,105,'#e4ebd6','#95a98e',1.35,5)
    a.ell(66,241,52,52,'#cddfca',TEAL,1.4);q=ease((t-.87)/.28)
    if q>.05:check(a,79,257,25,TEAL,3.4)
    a.text(136,243,'PASS',37,TEAL,'serif');a.text(137,286,'1 check run',17,'#596e5e','book')
    f=ease((t-.79)/.84);cursor(a,452-47*f,344-49*f,1.10)
    a.label(49,354,'PAYMENTS APP',RUST,13)
    return im


END=grain(1280,720,'#eee0bf',6621,1.82)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,93,'Debugging Theater',24,INK,'book');s.label(1129,83,'EP. 10',RUST,16)
s.text(49,230,'All Tests',72,INK,'book');s.text(44,315,'Passed.',104,RUST,'italic');edge(s,55,471,146,INK,3.45)
s.rect(585,180,611,395,'#c3ad87',r=7);s.rect(578,170,611,395,'#fff6e1','#a38f75',1.45,7)
s.rect(579,171,609,51,'#dec295',r=6);s.track(601,190,'PAYMENTS APP RELEASE NOTES',14,INK,tracking=1.5)
s.label(603,253,'FIXED',TEAL,14);s.text(602,283,'Duplicate payments',29,INK,'serif');edge(s,601,344,559)
s.label(603,375,'LIMITATIONS',RUST,14);s.text(601,407,'Payments.',35,RUST,'italic');edge(s,601,474,559)


def closing(t,publish):
    im=END.copy();s=Surface(im)
    if t<publish:
        s.rect(982,494,177,43,BLUE,r=4);s.text(1071,507,'Publish',18,CREAM,'bold','mt')
        q=ease((t-.20)/.87);cursor(s,939+135*q,551-35*q,.97)
    else:
        s.ell(604,502,24,24,'#dce7d5',TEAL,1);check(s,610,508,12,TEAL,1.8)
        s.text(645,505,'Release note published',19,TEAL,'bold')
    return im
