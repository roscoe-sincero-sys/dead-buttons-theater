"""Paper report artwork and title cards for Works for Me."""
import math
import sys
from story import ROOT

SERIES_ROOT = ROOT.parent
sys.path.extend((str(SERIES_ROOT/'for_the_record'), str(SERIES_ROOT/'all_in_favor')))
from draw import Surface, SIZE, px, ease, grain, cursor, padlock

INK='#312c2c'
DARK='#241f23'
PAPER='#f1e1c0'
CREAM='#fff4df'
RUST='#a44932'
SALMON='#f3ad87'
GOLD='#efc078'
TEAL='#286950'
MINT='#e2ebd7'
RULE='#cbb99d'
CAST_COLORS={'Brain':'#f5ac89','Pinky':'#a4d4cb','Harry':'#f0c47a','Kumar':'#c6d7ab'}


def check(s,x,y,span,color,w=3):
    s.line([(x,y+span*.48),(x+span*.33,y+span*.79),(x+span,y)],color,w)


def status(s,x,y,word,bg,fg):
    width=s.tw(word,12,'monob')+25
    s.rect(x,y,width,26,bg,r=4);s.label(x+12,y+8,word,fg,12)


def rule(s,x1,y,w,color=RULE,lw=1):s.line([(x1,y),(x1+w,y)],color,lw)


COVER=grain(1280,720,'#eedcbc',6215,2.1)
c=Surface(COVER)
c.poly([(648,0),(1280,0),(1280,720),(555,720)],'#b76b46')
c.poly([(675,0),(701,0),(607,720),(581,720)],'#cd8a5c')
c.line([(647,0),(555,720)],INK,2)
for row in range(17):
    for col in range(17):
        if col+row<21:c.ell(1240-col*12,45+row*12,1.8,1.8,'#d5a175')
c.track(55,62,'DEAD BUTTONS',18,INK,tracking=2.35);c.text(54,96,'Debugging Theater',30,INK,'book')
rule(c,55,154,456,'#b4a181',1.25);c.label(57,211,'EPISODE 06',RUST,16)
c.text(50,260,'Works for',74,INK,'book');c.text(46,347,'Me.',132,RUST,'italic')
rule(c,55,508,145,INK,3.6);c.text(54,573,'The payment test',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im)
    rise=ease((t-.12)/.63);a=s.at(669+55*(1-rise),160+40*(1-rise))
    a.poly([(13,52),(467,14),(495,396),(49,418)],'#ce9b62',INK,1.5)
    a.rect(34,53,472,367,'#8d4b38',r=7);a.rect(25,43,471,367,'#f7e8c7',INK,2.0,7)
    a.rect(26,44,469,51,'#e0c28a',r=5);a.track(47,63,'PAYMENT TEST',14,INK,tracking=1.8)
    a.text(47,129,'Staff account',29,INK,'serif');rule(a,47,205,418)
    a.text(47,241,'Customer account',29,INK,'serif');rule(a,47,319,418)
    a.rect(389,233,62,60,None,'#a99887',2.1,5)
    a.rect(389,122,62,60,'#dce8d1',TEAL,1.8,5)
    q=ease((t-.82)/.36)
    if q>.1:
        check(a,403,139,33,TEAL,4)
        if q<1:
            r=31+q*12;a.ell(420-r,152-r,2*r,2*r,None,'#91a981',1.9)
    shift=ease((t-1.02)/.79);cursor(a,472-59*shift,130+131*shift,1.25)
    a.label(47,352,'SAME INVOICE',RUST,13)
    return im


END=grain(1280,720,'#f0e1c0',2415,1.9)
s=Surface(END)
s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);rule(s,55,140,1168)
s.track(55,63,'DEAD BUTTONS',17,INK,tracking=1.4);s.text(55,93,'Debugging Theater',23,INK,'book');s.label(1140,85,'EP. 06',RUST,16)
s.text(50,232,'Works for',71,INK,'book');s.text(47,316,'Me.',120,RUST,'italic');rule(s,55,471,144,INK,3.4)
s.rect(586,176,611,369,'#c3ac83',r=7);s.rect(578,168,611,369,'#fff8e7','#ab957a',1.4,7)
s.rect(579,169,609,49,'#ddc193',r=5);s.track(603,185,'PAYMENTS DASHBOARD',15,INK,tracking=1.7)
for y,text in [(256,'Open payment tickets'),(386,'Successful customer payments')]:
    s.text(606,y+15,text,28,INK,'book');rule(s,603,y+98,558)
s.rect(712,581,457,43,None,RUST,1.9,3);s.track(742,595,'INCIDENT TICKET CLOSED',16,RUST,tracking=1.75)


def closing(t,colored):
    im=END.copy();s=Surface(im)
    s.text(1139,255,'0',63,TEAL if t>=colored else INK,'narrow','rt')
    s.text(1139,385,'0',63,RUST,'narrow','rt')
    if t<colored+.20:
        p=ease((t-.48)/.91);x=1004+108*p;y=369-50*p
        cursor(s,x,y,.92)
        if t>=colored:
            r=5+48*(t-colored);s.ell(x-r,y-r,2*r,2*r,None,'#3d8961',2)
    return im
