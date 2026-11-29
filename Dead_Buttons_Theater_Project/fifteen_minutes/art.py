"""Draw the standup timer, calendar, and follow-up agenda."""

from functools import lru_cache
import math
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2c3843'
DARK='#2c3843'
PAPER='#f3e5cb'
CREAM='#fff6e5'
SLATE='#3b5964'
RUST='#a94b38'
TEAL='#3d6655'
MINT='#dce9d9'
GOLD='#f0ca80'
SALMON='#efa98d'
GRAY='#585c57'
RULE='#c8ba9f'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a1d7d3','Harry':GOLD,'Kumar':'#c9dcb1'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,label,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,label,17,CREAM,'bold')
    s.label(719,15,'SCREEN SHARE','#e4d8c7',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,121,sub,17,GRAY)


def check(s,x,y,label,done):
    s.rect(x,y,19,19,MINT if done else CREAM,RULE,1,4)
    if done:
        s.line([(x+4,y+8),(x+8,y+13),(x+15,y+5)],TEAL,1.8)
    s.text(x+30,y+1,label,17,INK)


def standup(t,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Meeting Planner','Daily standup','9:00–9:15 AM')
    limit=events['limit']
    elapsed=max(0,900-math.ceil(max(0,limit-t)))
    ended=t>=limit
    s.rect(29,164,380,302,CREAM,RULE,1,8)
    s.label(49,186,'ELAPSED',RUST if ended else SLATE,13)
    seconds=f'{elapsed//60:02}:{elapsed%60:02}'
    s.text(46,227,seconds,69,RUST if ended else INK,'monob')
    rule(s,48,328,341)
    s.rect(48,361,341,11,'#ded4bf',r=5)
    s.rect(48,361,341*(elapsed/900),11,RUST if ended else SLATE,r=5)
    s.text(48,398,'Time is up' if ended else '15 minutes allotted',19,RUST if ended else GRAY,'bold' if ended else 'sans')

    s.rect(432,164,391,302,'#eadcc1',RULE,1,8)
    s.label(451,186,'PINKY’S UPDATE',SLATE,12)
    s.text(449,225,'Payment page error',27,INK,'serif')
    s.text(451,263,'Waiting for screen share',17,GRAY)
    rule(s,451,307,351)
    check(s,452,333,'Logged in tracker',t>=by_key['yes']['speech_end']-.12)
    check(s,452,381,'Support notified',t>=by_key['twice']['speech_end']-.12)
    return im


def slot(s,x,y,w,time,title,current=False):
    s.rect(x,y,w,82,MINT if current else CREAM,TEAL if current else RULE,1.25,7)
    s.text(x+18,y+28,time,18,SLATE,'monob')
    s.line([(x+194,y+16),(x+194,y+66)],RULE,1)
    s.text(x+214,y+27,title,22,INK,'bold')


@lru_cache(maxsize=4)
def calendar_plate(details,revealed):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Meeting Planner','Meeting calendar','Today')
    slot(s,29,164,794,'9:00–9:15 AM','Daily standup',True)
    slot(s,29,263,794,'9:15–9:30 AM','Keeping standups to 15 minutes' if revealed else 'Next meeting')
    if details:
        s.label(30,370,'SAME FOUR PARTICIPANTS · SAME CALL LINK',TEAL,12)
    else:
        s.text(30,370,'The next slot is booked.',17,RUST,'bold')
    s.rect(609,409,214,40,'#ded8cb','#c0b8a9',1,5)
    padlock(s,623,422,GRAY)
    s.text(647,420,'Extend Meeting',17,GRAY,'bold')
    return im


def calendar(t,b,by_key,events):
    im=calendar_plate(t>=by_key['same']['speech_end']-.12,
                      t>=by_key['keep']['start']+.20)
    if b['key'] not in {'extend','grey','row','right'}:
        return im
    im=im.copy()
    s=Surface(im)
    at=events['extend']
    f=ease((t-at+.37)/.37)
    x,y=530+189*f,206+224*f
    if b['key'] in {'row','right'}:
        f=ease((t-by_key['row']['start']-.28)/.56)
        x,y=719-326*f,430-224*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.7)
    cursor(s,x,y,.77)
    return im


def followup(t,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Meeting Planner','Keeping standups to 15 minutes','9:15–9:30 AM · Same call')
    s.rect(29,163,791,304,CREAM,RULE,1,8)
    s.label(49,188,'FOLLOW-UP AGENDA',SLATE,13)
    elapsed=int(max(0,t-events['next']))
    s.text(669,178,f'00:{elapsed:02}',28,SLATE,'monob')
    rule(s,49,233,749)
    if t>=by_key['review']['start']+.18:
        s.rect(49,259,751,66,MINT,r=6)
        s.text(66,279,'Discuss where the time went',24,INK,'bold')
    s.text(52,362,'Payment page error',25,GRAY,'serif')
    s.label(52,404,'STILL WAITING FOR SCREEN SHARE',RUST,12)
    return im


TITLE_BG=grain(1280,720,'#efdfc1',2701,1.55)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(730,0),(1280,0),(1280,720),(682,720)],SLATE)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,88,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,557)
    s.text(56,226,'Fifteen',101,INK,'serif')
    s.text(55,338,'Minutes.',106,RUST,'italic')
    rule(s,62,584,550)
    s.label(64,614,'EPISODE 27',SLATE,16)

    x,y=792,169
    s.ell(x+9,y+12,352,352,'#2d4752')
    s.rect(x+147,y-35,57,41,GOLD,'#583d2d',1.6,5)
    s.ell(x,y,352,352,'#e1c186',INK,2.8)
    s.ell(x+23,y+23,306,306,CREAM,RULE,1.4)
    for i in range(12):
        a=math.radians(i*30-90)
        s.line([(x+176+137*math.cos(a),y+176+137*math.sin(a)),
                (x+176+146*math.cos(a),y+176+146*math.sin(a))],SLATE,2.5)
    sweep=246+24*ease((t-.17)/1.33)
    s.arc(x+40,y+40,272,272,180,sweep,RUST,5)
    s.text(x+176,y+127,'15:00',62,INK,'monob','mt')
    s.text(x+176,y+215,'DAILY STANDUP',19,RUST,'monob','mt')
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(749,0),(1280,0),(1280,720),(702,720)],SLATE)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(56,217,'Fifteen',92,INK,'serif')
    s.text(55,326,'Minutes.',104,RUST,'italic')
    rule(s,63,499,600)
    s.label(64,527,'EPISODE 27',SLATE,16)

    s.rect(767,153,450,407,'#2d4652',r=8)
    a=s.at(756,141)
    a.rect(0,0,450,407,CREAM,RULE,1.2,8)
    a.label(24,24,'TODAY’S CALENDAR',SLATE,15)
    a.label(24,76,'9:00–9:15 AM',SLATE,13)
    a.text(24,102,'Daily standup',26,INK,'serif')
    rule(a,24,145,399)
    a.label(24,173,'9:15–9:30 AM',SLATE,13)
    a.text(24,200,'Keeping standups to 15 minutes',25,INK,'serif')
    rule(a,24,246,399)
    if t>=stamp:
        y=285-5*(1-ease((t-stamp)/.18))
        a.rect(24,y,402,55,None,RUST,2.5,4)
        a.track(90,y+17,'SAME CALL LINK',22,RUST,'monob',1.8)
    return s.im
