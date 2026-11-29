"""Draw the audit report, sign-in form, and title cards."""

from functools import lru_cache
import math
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W, H = 852, 497
INK = '#293841'
DARK = '#26343d'
PAPER = '#f1e6d0'
CREAM = '#fff6e5'
RUST = '#a64e37'
TEAL = '#366855'
MINT = '#dce9dd'
GOLD = '#f0cb84'
SALMON = '#f3a98c'
RULE = '#c5b89f'
GRAY = '#5b5d59'
CAST_COLORS = {'Brain': SALMON, 'Pinky': '#a2d7d3', 'Harry': GOLD, 'Kumar': '#c9dcb1'}


def rule(s, x, y, width, color=RULE):
    s.line([(x,y), (x+width,y)],color)


def pill(s, x, y, word, color=TEAL, background=MINT):
    w = s.tw(word,12,'monob')+25
    s.rect(x,y,w,24,background,r=12)
    s.label(x+12,y+7,word,color,12)


def boxes(s, x, y, size=29, gap=7, active=True):
    for i in range(6):
        s.rect(x+i*(size+gap),y,size,size+7,CREAM,TEAL if i==0 and active else RULE,1.5,4)


def waiting(s, left=542, top=176):
    a = s.at(left,top)
    a.rect(0,0,283,296,'#f0e4cf',RULE,1,8)
    a.label(19,17,'PINKY’S SIGN-IN',RUST,12)
    a.text(19,47,'Check your inbox',28,INK,'bold')
    a.text(19,86,'Enter the verification code.',17,INK)
    boxes(a,20,122,33,8)
    a.rect(20,180,242,37,'#d9d6ce','#c2bdb1',1,4)
    a.text(141,189,'Verify',17,GRAY,'bold','mt')
    a.ell(20,240,8,8,RUST)
    a.text(36,235,'Waiting for code',17,RUST,'bold')
    a.label(20,266,'REQUESTED AT 2:26 PM',GRAY,11)


def window(s, title):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,40,DARK)
    s.ell(16,15,9,9,SALMON)
    s.text(37,11,title,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#ddd6cb',12)


@lru_cache(maxsize=2)
def report_plate(source_seen):
    im = Image.new('RGB',(px(W),px(H)))
    s = Surface(im)
    window(s,'Payment Portal')
    s.text(27,61,'Sign-in audit',40,INK,'serif')
    pill(s,704,69,'READ ONLY',GRAY,'#e4d9c6')
    s.label(30,120,'2:26 PM',INK,13)
    s.label(769,120,'2:34 PM',INK,13)
    rule(s,30,146,791,TEAL)
    for i in range(9):
        x=30+i*791/8
        s.line([(x,141 if i in {0,8} else 144), (x,152)],TEAL,1.5)

    s.rect(26,176,496,296,CREAM,RULE,1,8)
    s.text(45,191,'100%',65,TEAL,'serif')
    s.text(238,207,'Successful sign-ins',22,INK,'bold')
    s.text(239,237,'12 of 12 records',17,GRAY)
    rule(s,45,273,456)
    s.label(45,285,'TIME',GRAY,11)
    s.label(175,285,'EVENT',GRAY,11)
    s.label(414,285,'RESULT',GRAY,11)
    for i,time in enumerate(('2:26:44','2:29:03','2:33:52')):
        y=310+i*22
        s.text(45,y,time,14,INK,'mono')
        s.text(175,y,'Session created',15,INK)
        s.text(414,y,'Success',14,TEAL,'bold')

    s.rect(44,389,243,37,'#d9d6ce','#b9b4ab',1,4)
    padlock(s,57,399,GRAY)
    s.text(79,399,'Include Failed Attempts',16,GRAY,'bold')
    if source_seen:
        s.rect(38,436,466,29,MINT,r=4)
        s.label(48,444,'SOURCE',TEAL,12)
        s.text(124,442,'Completed sign-ins only',16,TEAL,'bold')
    waiting(s)
    return im


def report(t, beat, events):
    key=beat['key']
    source_seen=key in {'filter','mine','none'}
    im=report_plate(source_seen)
    if key not in {'include','grey','middle','still'}:
        return im
    im=im.copy()
    s=Surface(im)
    first=events['first_click']
    second=events['second_click']
    a=ease((t-first+.35)/.35)
    b=ease((t-second+.40)/.40)
    x=309*(1-a)+108*a+56*b
    y=455*(1-a)+407*a
    click=second if t>=second else first
    if 0<=t-click<=.28:
        f=(t-click)/.28
        r=6+20*f
        s.ell(x-r,y-r,r*2,r*2,None,'#af583f' if f<.5 else '#d5aa8e',1.7)
    cursor(s,x,y,.78)
    return im


@lru_cache(maxsize=1)
def notes_plate():
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes')
    s.text(31,65,'Audit findings',39,INK,'serif')
    s.label(34,123,'2:26–2:34 PM',RUST,13)
    s.rect(27,176,495,296,CREAM,RULE,1,8)
    s.label(47,197,'FINDING',TEAL,13)
    for y in (269,382):
        rule(s,47,y,454)
    waiting(s)
    return im


def notes(t, beat, events):
    im=notes_plate().copy()
    s=Surface(im)
    phrase='No failures observed.'
    typed=events['typed']
    if t>=typed:
        chars=min(len(phrase),1+int((t-typed)*43))
        s.text(47,228,phrase[:chars],25,INK,'bold')
    if beat['key'] in {'observer','observe','boxes'}:
        s.label(47,300,'OBSERVER',TEAL,13)
        s.text(47,326,'Pinky',26,INK,'bold')
    if beat['key']=='boxes':
        s.label(47,405,'OBSERVATION',TEAL,12)
        s.text(47,431,'Six empty boxes',22,INK,'bold')
    return im


def line_for_hand(s, cx, cy, length, angle, color, width):
    radians=math.radians(angle-90)
    s.line([(cx,cy),(cx+length*math.cos(radians),cy+length*math.sin(radians))],color,width)


TITLE_BG = grain(1280,720,'#efe1c5',201,1.45)


def title(t):
    im=TITLE_BG.copy()
    s=Surface(im)
    s.poly([(686,0),(1280,0),(1280,720),(651,720)],TEAL)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(62,87,'Debugging Theater',35,INK,'serif')
    rule(s,62,145,535)
    s.text(63,215,'The',48,INK,'serif')
    s.text(58,275,'Eight-Minute',83,INK,'serif')
    s.text(59,373,'Audit.',100,RUST,'italic')
    rule(s,62,579,539)
    s.label(62,611,'EPISODE 20',TEAL,16)

    s.rect(771,114,413,498,'#2c5647',r=12)
    s.rect(755,101,410,494,CREAM,'#223e35',2,12)
    s.rect(870,85,179,35,'#bc8c49','#68522d',1.4,7)
    s.rect(900,97,119,9,'#ebc97c',r=4)
    s.label(796,148,'AUDIT WINDOW',TEAL,16)
    cx,cy=960,337
    s.ell(cx-131,cy-131,262,262,'#eee0c5',DARK,3)
    s.ell(cx-112,cy-112,224,224,CREAM,RULE,1)
    for i in range(60):
        a=math.radians(i*6-90)
        beam=101 if i%5==0 else 106
        s.line([(cx+beam*math.cos(a),cy+beam*math.sin(a)),
                (cx+111*math.cos(a),cy+111*math.sin(a))],INK if i%5==0 else RULE,
               2.1 if i%5==0 else 1)
    s.arc(cx-116,cy-116,232,232,66,114,RUST,5)
    minute=26+8*ease((t-.27)/1.50)
    line_for_hand(s,cx,cy,65,(2+minute/60)*30,INK,6)
    line_for_hand(s,cx,cy,90,minute*6,RUST,4)
    s.ell(cx-6,cy-6,12,12,DARK)
    s.text(cx,516,'2:26–2:34 PM',38,INK,'serif','mt')
    return im


def closing(t, stamp):
    im=TITLE_BG.copy()
    s=Surface(im)
    s.poly([(788,0),(1280,0),(1280,720),(753,720)],TEAL)
    s.track(65,74,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(65,103,'Debugging Theater',29,INK,'serif')
    s.text(61,219,'The Eight-Minute',67,INK,'serif')
    s.text(61,302,'Audit.',97,RUST,'italic')
    rule(s,65,476,614)
    s.label(65,506,'EPISODE 20',TEAL,16)

    x,y=843,116
    s.rect(x+10,y+11,347,487,'#284d40',r=8)
    a=s.at(x,y)
    a.rect(0,0,347,487,CREAM,RULE,1.2,8)
    a.label(24,26,'AUDIT FINDINGS',TEAL,15)
    a.text(24,59,'2:26–2:34 PM',29,INK,'serif')
    rule(a,23,109,300)
    a.text(23,138,'No failures observed.',25,INK,'bold')
    a.label(24,216,'OBSERVER',TEAL,12)
    a.text(24,240,'Pinky',24,INK,'bold')
    boxes(a,24,298,40,9,False)
    a.label(24,362,'STILL WAITING FOR CODE',RUST,13)
    if t>=stamp:
        lift=5*(1-ease((t-stamp)/.18))
        a.rect(26,410-lift,290,43,None,RUST,2.2,4)
        a.track(51,423-lift,'OBSERVER PRESENT',16,RUST,'monob',1.7)
    return im
