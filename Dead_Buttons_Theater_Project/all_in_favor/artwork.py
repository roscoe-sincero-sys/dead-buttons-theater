"""Episode artwork and animated paper props, in 1280 × 720 layout coordinates."""
import sys
import math
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw
from story import ROOT, CAST

SERIES = ROOT.parent / 'for_the_record'
sys.path.append(str(SERIES))
from draw import Surface, px, ease, grain, cursor, padlock, face, SIZE

NAVY='#182e39'; DARK='#122630'; STEEL='#375261'; PALE='#f7e9cc'; WHITE='#fff8ea'; RED='#ae4e3b'; SALMON='#f1aa87'; GREEN='#316e60'; MINT='#b9d3c0'; GOLD='#efc77e'; RULE='#c8b99a'
COLORS={'Brain':'#f7aa8d','Pinky':'#94d4cf','Harry':'#f1ca7e','Kumar':'#b8d2a9'}

def tickmark(s,x,y,size,color,width=3):
    s.line([(x,y+size*.50),(x+size*.36,y+size*.83),(x+size,y)],color,width)

def dial(s,cx,cy,r,seconds=0,paper=PALE,accent=RED,ink=NAVY,animated=False):
    s.ell(cx-r,cy-r,2*r,2*r,paper,ink,2.8)
    for i in range(60):
        if r<53 and i%5:continue
        z=math.pi*i/30;length=.17*r if i%5==0 else .055*r
        inside=r*.88-length;outside=.88*r
        s.line([(cx+inside*math.sin(z),cy-inside*math.cos(z)),(cx+outside*math.sin(z),cy-outside*math.cos(z))],ink,2.3 if i%5==0 else .7)
    # Hands that resemble a ballot check on the cover. The desktop keeps ordinary time.
    if animated:
        angles=(-1.02-.07*math.sin(seconds*2.4), .74+.13*math.sin(seconds*2.8))
    else:
        angles=(2*math.pi*(10*3600+8*60+seconds)/43200,2*math.pi*(8*60+seconds)/3600)
    for a,l,w in [(angles[0],r*.44,4.0),(angles[1],r*.72,3.0)]:s.line([(cx,cy),(cx+l*math.sin(a),cy-l*math.cos(a))],ink,w)
    z=seconds*math.pi/30;s.line([(cx-.13*r*math.sin(z),cy+.13*r*math.cos(z)),(cx+.75*r*math.sin(z),cy-.75*r*math.cos(z))],accent,1.5);s.ell(cx-3.5,cy-3.5,7,7,accent)

def slanted_texture(s,x,y,w,h,color):
    for n in range(-int(h),int(w),11):
        u=max(n,0);v=min(w,n+h)
        if v<=u:continue
        s.line([(x+u,y+h-(u-n)),(x+v,y+h-(v-n))],color,.8)

def ballot_box(s,progress=0):
    # A cut-paper ballot box whose seal is a clock. The ballot sinks behind the lid.
    s.poly([(34,338),(320,394),(477,326),(207,274)],'#243f48')
    top=[(45,158),(182,111),(438,151),(313,209)];front=[top[0],top[3],(313,376),(46,324)];side=[top[3],top[2],(438,316),(313,376)]
    s.poly(front,'#cf7352',NAVY,2.6);s.poly(side,'#8a493c',NAVY,2.6);s.poly(top,'#efb67d',NAVY,2.6)
    for i in range(4):s.line([(325,226+i*33),(427,179+i*33)],'#9b5845',1)
    s.poly([(107,155),(231,122),(346,143),(220,179)],'#b88058')
    s.poly([(132,153),(235,129),(329,143),(226,169)],NAVY)
    # Paper coordinates are based on the slot so no white card crosses its front lip.
    drop=62*ease(progress);y=28+drop
    c=s.at(150,y)
    c.poly([(4,3),(134,-28),(161,72),(31,102)],'#c2b69a',NAVY,1.4)
    c.poly([(0,0),(129,-31),(155,68),(27,99)],WHITE,NAVY,1.6)
    c.rect(37,20,29,29,None,NAVY,2);tickmark(c,42,23,22,RED,4.5)
    c.line([(76,27),(121,16)],'#878775',2);c.line([(78,36),(118,26)],'#9b937d',1.5)
    # Foreground paper mask follows the slot edge.
    s.poly([(132,155),(226,170),(330,144),(351,145),(314,196),(132,169)],'#efb67d')
    s.line([(132,154),(225,169),(329,143)],NAVY,2)
    s.poly(front,'#cf7352',NAVY,2.6);s.line([(54,174),(300,221)],'#edb079',1.5)
    dial(s,178,262,51,progress*6,PALE,RED,NAVY,True)
    s.line([(70,304),(109,312)],'#83493c',2);s.line([(247,338),(287,346)],'#83493c',2)

TITLE_BASE=grain(1280,720,'#f1e2bf',316,2.05)
BASE_TITLE=TITLE_BASE.copy();top=Surface(BASE_TITLE)
top.poly([(756,0),(1280,0),(1280,720),(625,720)],'#305666')
top.poly([(782,0),(805,0),(670,720),(647,720)],'#416471')
top.line([(755,0),(624,720)],NAVY,2)
# A small run of registration marks gives the film's art the look of a printed ballot.
for y in (75,645):
    top.line([(43,y),(55,y)],'#9f9477',1);top.line([(49,y-6),(49,y+6)],'#9f9477',1)
for col in range(12):
    for row in range(9):
        if col+row>13:continue
        x=1232-col*10;y=65+row*10;top.ell(x,y,1.6,1.6,'#65818b')
top.track(75,70,'DEAD BUTTONS',19,NAVY,tracking=2.7);top.text(73,100,'Debugging Theater',30,NAVY,'book');top.line([(75,158),(606,158)],'#b5a886',1.2)
top.label(75,203,'EPISODE 03',RED,16);top.text(69,254,'All in',87,NAVY,'book');top.text(64,350,'Favor?',130,RED,'italic');top.line([(77,530),(227,530)],NAVY,3)
top.text(75,595,'A vote on the server clock',25,NAVY,'book')

def opener(t):
    im=BASE_TITLE.copy();s=Surface(im);ballot_box(s.at(704,167,1.13),max(0,min(1,(t-.12)/1.42)));return im

@lru_cache(maxsize=1)
def endplate():
    im=grain(1280,720,'#f2e1bb',298,1.85);s=Surface(im)
    s.rect(0,0,1280,23,NAVY);s.rect(0,696,1280,24,NAVY);s.line([(69,135),(1210,135)],'#a99c7a',1.35)
    s.track(69,75,'DEAD BUTTONS',17,NAVY,tracking=1.6);s.text(69,103,'Debugging Theater',20,NAVY,'book');s.label(1120,94,'EP. 03',RED,16)
    s.label(72,189,'FINAL VOTE',RED,16);s.text(65,250,'Motion',89,NAVY,'book');s.text(61,344,'denied.',106,RED,'italic');s.line([(74,513),(176,513)],NAVY,3)
    s.text(72,578,'The server keeps its time.',24,NAVY,'book')
    s.rect(640,186,573,309,'#c2ad87',r=4);s.rect(633,179,573,309,WHITE,NAVY,1.3,4);s.label(665,215,'LICENSE POLL',STEEL,15)
    s.text(665,266,'Renew the license',35,GREEN,'serif');s.text(1168,260,'3',54,GREEN,'narrow','rt');s.line([(665,335),(1166,335)],RULE)
    s.text(665,371,'Roll back the clock',31,'#855043','book');s.text(1168,363,'1',52,'#855043','narrow','rt')
    s.label(665,446,'4 BALLOTS CAST',STEEL,13)
    return im

def ended(t):
    im=endplate().copy();s=Surface(im)
    if t>.25:
        scale=1.0+.06*(1-ease((t-.25)/.20));c=s.at(898,545,scale)
        c.rect(0,0,290,49,None,RED,2.2,2);c.rect(4,4,282,41,None,RED,1,2);c.track(26,16,'POLL CLOSED',17,RED,'monob',2.8)
    return im
