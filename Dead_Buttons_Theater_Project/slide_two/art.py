"""Shared colors and illustrated title cards for Slide Two."""
import math
import sys
from functools import lru_cache
from story import ROOT

SERIES_ROOT = ROOT.parent
sys.path.extend((str(SERIES_ROOT/'for_the_record'), str(SERIES_ROOT/'all_in_favor')))
from draw import Surface, SIZE, px, ease, grain, cursor, padlock

INK = '#29243a'
DARK = '#201b31'
PLUM = '#473953'
LILAC = '#ded9ea'
PAPER = '#f3e4c2'
CREAM = '#fff5df'
RUST = '#9e4637'
SALMON = '#f3a88a'
GOLD = '#ebc377'
TEAL = '#2a705b'
MINT = '#c7e1c3'
RULE = '#bdb099'
CAST_COLORS = {'Brain':'#f4a584', 'Pinky':'#91d0cd', 'Harry':'#edc579', 'Kumar':'#bed6b0'}


def check(s,x,y,d,color,width=4):
    s.line([(x,y+d*.52),(x+d*.34,y+d*.85),(x+d,y)],color,width)


def chip(s,x,y,word,fill,ink=CREAM,size=12):
    w=s.tw(word,size,'monob')+24
    s.rect(x,y,w,size+15,fill,r=4)
    s.label(x+12,y+8,word,ink,size)


def rotated_card(s, x,y,w,h,angle, fill, label):
    """A slightly splayed stack of printed slide thumbnails."""
    rad=math.radians(angle);c=math.cos(rad);z=math.sin(rad)
    def point(x1,y1):return (x+x1*c-y1*z,y+x1*z+y1*c)
    corners=[(0,0),(w,0),(w,h),(0,h)]
    s.poly([point(x1+4,y1+8) for x1,y1 in corners],'#332840')
    s.poly([point(*p) for p in corners],fill,INK,2.6)
    s.line([point(16,40),point(w-17,40)],'#b9a486',1.5)
    ax,ay=point(18,16)
    s.label(ax,ay,label,INK,13)


COVER=grain(1280,720,'#eaddc0',4047,2.05)
cover=Surface(COVER)
cover.poly([(681,0),(1280,0),(1280,720),(593,720)],'#57435f')
cover.poly([(694,0),(723,0),(635,720),(606,720)],'#705472')
cover.line([(681,0),(593,720)],INK,2)
for row in range(17):
    for col in range(18):
        x=1219-col*12;y=40+row*13
        if col+row<17:cover.ell(x,y,1.8,1.8,'#89738c')
cover.track(55,63,'DEAD BUTTONS',18,INK,tracking=2.4)
cover.text(54,95,'Debugging Theater',30,INK,'book')
cover.line([(56,156),(519,156)],'#aa9980',1)
cover.label(57,203,'EPISODE 04',RUST,16)
cover.text(51,248,'Slide',99,INK,'book')
cover.text(48,352,'Two.',143,RUST,'italic')
cover.line([(58,520),(209,520)],INK,4)
cover.text(54,575,'The recovery demo',28,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im)
    for i,(x,y,a,fill,label) in enumerate([(761,190,-12,'#cfbea6','01'),(789,172,9,'#eacf9a','03')]):
        slide=ease((t-i*.12)/.75)
        rotated_card(s,x+(1-slide)*42,y+(1-slide)*26,384,277,a,fill,label)
    shift=(1-ease((t-.15)/.65))*46
    c=s.at(724+shift,223+shift*.11)
    c.rect(6,10,439,292,'#34273d',r=7)
    c.rect(0,0,439,292,PAPER,INK,2.4,7)
    c.rect(2,2,435,42,'#dcb889',r=5)
    c.label(18,17,'02',INK,13)
    c.line([(55,22),(411,22)],'#b5906d',1.5)
    c.ell(135,61,169,169,TEAL,INK,2.8)
    c.ell(152,78,135,135,None,'#85b58a',1.7)
    check(c,178,115,83,CREAM,10)
    c.rect(149,253,143,8,'#b69a75',r=2)
    q=ease((t-.86)/.64);cursor(c,358-103*q,254-45*q,.9+q*1.4)
    age=t-1.52
    if 0<age<.45:
        r=10+79*age;c.ell(255-r,210-r,2*r,2*r,None,'#dfa763',2.8)
    return im


@lru_cache(maxsize=1)
def endpaper():
    im=grain(1280,720,'#f4e6c9',7866,1.92);s=Surface(im)
    s.rect(0,0,1280,22,INK);s.rect(0,698,1280,22,INK)
    s.track(57,62,'DEAD BUTTONS',17,INK,tracking=1.7)
    s.text(55,91,'Debugging Theater',25,INK,'book')
    s.label(1148,84,'EP. 04',RUST,16);s.line([(55,137),(1225,137)],'#b7a88b',1.2)
    s.text(52,231,'Slide',87,INK,'book');s.text(47,332,'Two.',128,RUST,'italic')
    s.line([(55,496),(183,496)],INK,4)
    s.rect(542,185,658,376,'#c9b48e',r=6)
    s.rect(535,178,658,376,'#fff8e9','#8f7d6d',1.5,6)
    s.rect(536,179,656,54,'#e2c89d',r=5)
    s.label(559,201,'HARRY’S MEETING MINUTES',INK,15)
    s.label(561,273,'PHASE 1','#655366',15);s.text(561,305,'Demonstrate recovery.',35,INK,'book')
    s.ell(1102,299,40,40,'#e3edda',TEAL,1);check(s,1113,311,19,TEAL,2.5)
    s.line([(558,371),(1163,371)],'#d1c4ab',1)
    s.label(561,415,'PHASE 2','#655366',15);s.rect(1109,445,26,26,None,'#9b785e',1.7,2)
    return im


def closing(t):
    im=endpaper().copy();s=Surface(im)
    line='Sign in. Renew the license.'
    s.text(560,447,line[:max(0,int((t-.20)*41))],34,INK,'book')
    if t>.8:
        q=ease((t-.80)/.26);c=s.at(678,593,1.03-.03*q)
        c.rect(0,0,492,44,None,RUST,1.7,2);c.track(23,13,'APP STATUS: LICENSE EXPIRED',17,RUST,tracking=1.0)
    return im
