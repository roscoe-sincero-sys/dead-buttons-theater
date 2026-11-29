"""Refund receipt, previous-episode playback and incident notes."""
from functools import lru_cache
from pathlib import Path
import math
from PIL import Image
from story import ROOT,REPLAY_KEYS
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,pen,
                 INK,DARK,SLATE,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,RULE)

W,H=852,497
NAV='#475674'
PANEL='#faf3e6'
MUTED='#62666e'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.45,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#e1dfeb','sans','rt')
    return im


def heading(s,title,sub):
    s.text(28,81,title,41,INK,'serif');s.text(31,143,sub,18,MUTED,'book');edge(s,31,176,790)


def ring(s,x,y,age,color=RUST):
    if 0<=age<.35:
        r=6+50*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.2 if age<.19 else 1)


@lru_cache(maxsize=1)
def refunded():
    im=shell('Brain','Refund confirmation');s=Surface(im)
    heading(s,'Refund review','Invoice TEST-1042 · Test mode')
    s.rect(29,212,791,212,'#ebeedf','#b8c7b5',1.2,6)
    s.ell(53,235,67,67,'#d9e8d4',TEAL,1.3);check(s,70,252,32,TEAL,3.3)
    s.text(142,237,'Refund completed',37,TEAL,'serif');s.text(142,292,'Three extra test payments',21,INK,'book')
    s.text(794,236,'$3.00',42,INK,'serif','rt');s.label(712,291,'REFUNDED',TEAL,13)
    edge(s,54,349,740,'#c3cfbc');s.text(54,373,'Original $1.00 test payment remains.',19,'#546b5e','book')
    return im


FRAME_COUNTS={key:len(list((ROOT/'replay'/key).glob('*.jpg'))) for key in REPLAY_KEYS}


@lru_cache(maxsize=110)
def old_frame(key,i):
    return Image.open(ROOT/'replay'/key/f'{i:04}.jpg').convert('RGB')


def playback(t,b,source,events):
    key=source['key'];source_start=source['source']['start'];src_end=source['source']['end'];elapsed=max(0,min(src_end-source_start-.065,t-source['start']))
    paused=b['key']=='pause' and t>=events['pause'];loading=b['key']=='play'
    index=max(1,min(FRAME_COUNTS[key],round(elapsed*24)+1));which=list(REPLAY_KEYS).index(key)+1
    im=shell('Harry','Recording from the payment test','#e2dcd7');s=Surface(im)
    s.text(22,56,'Meeting playback',29,INK,'serif');chip(s,692,57,'EPISODE 08','#c8ceda',INK)
    s.rect(21,100,814,344,'#293849',INK,1.4,5)
    s.asset(old_frame(key,index),22,105)
    s.rect(22,103,168,29,'#29384c',r=3);s.label(32,112,f'REPLAY  /  CLIP {which}',CREAM,12)
    s.rect(21,449,813,36,'#33415b',r=4)
    if paused or loading:s.poly([(37,456),(37,477),(53,466)],CREAM)
    else:
        s.rect(37,458,5,16,CREAM,r=1);s.rect(47,458,5,16,CREAM,r=1)
    s.text(65,459,f'00:{source_start+elapsed:05.2f}',13,CREAM,'mono')
    start=205;end=643;progress=(which-1+elapsed/max(.02,src_end-source_start))/3
    s.line([(start,466),(end,466)],'#7185a2',2);s.line([(start,466),(start+(end-start)*progress,466)],'#d8a27e',2.4)
    at=start+(end-start)*progress;s.ell(at-3.5,462.5,7,7,'#efba8f')
    label='PAUSED' if paused else 'READY' if loading and t<events['play'] else 'PLAYING';s.label(726,459,label,CREAM,12)
    return im


NOTES=grain(W,H,'#efdfbd',9469,1.6)


def paper_header(im,title):
    s=Surface(im);s.rect(0,0,W,40,'#d8bc8b');s.track(27,14,'HARRY’S MEETING MINUTES',13,INK,tracking=1.35)
    s.text(30,77,title,43,INK,'serif');edge(s,31,149,787)
    return s


def diagnosis(t,b):
    im=NOTES.copy();s=paper_header(im,'Refund incident')
    s.rect(30,190,790,225,'#fff0d1','#cdb693',1.2,5)
    s.label(53,215,'PROPOSED CAUSE' if b['key']=='four' else 'CAUSE','#78614d',13)
    phrase='Pinky clicked Pay Now four times.' if b['key']=='four' else 'Pinky followed instructions.'
    p=ease((t-b['start']-.23)/1.19);s.text(51,264,phrase[:round(p*len(phrase))],31,INK,'book')
    edge(s,52,347,745);s.text(53,370,'Invoice TEST-1042',16,'#756d62','mono')
    return im


def tally(t,b):
    im=NOTES.copy();s=paper_header(im,'What the recording shows')
    for i,(text,n) in enumerate([('Click it','1'),('Click again','1'),('Double-click','2')]):
        x=30+i*265;delay=.15+.26*i;p=ease((t-b['start']-delay)/.40)
        s.rect(x,195,259,160,'#faf0d3','#cfb990',1.2,5)
        s.label(x+18,217,f'INSTRUCTION {i+1}',RUST,12);s.text(x+18,256,text,25,INK,'serif')
        if p>.15:s.text(x+19,310,n+(' click' if n=='1' else ' clicks'),19,TEAL,'bold')
    edge(s,30,397,790);s.text(31,425,'Three instructions',23,INK,'serif');s.text(817,419,'Four clicks',31,TEAL,'serif','rt')
    return im


@lru_cache(maxsize=2)
def controls_bg(host):
    im=shell('Harry' if host else 'Brain','Recording controls','#faf3e8');s=Surface(im)
    heading(s,'Meeting recording','Current call · Refund review')
    s.rect(29,215,793,213,'#ece6e5','#c5b9c4',1.1,5)
    s.ell(51,240,38,38,'#b35955');s.ell(62,251,16,16,'#ffd6b7')
    s.text(109,248,'Recording in progress',29,INK,'serif');s.text(54,308,'You are the host.' if host else 'Only the host can stop this recording.',18,MUTED,'book')
    if host:
        s.rect(548,351,253,50,'#a6554e',r=5);s.text(674,367,'Stop Recording',19,CREAM,'bold','mt')
    else:
        s.rect(548,351,253,50,'#e4dee1','#bfb4bd',1,5);padlock(s,566,367,'#9a8c95');s.text(687,367,'Stop Recording',19,'#8b808b','bold','mt')
    return im


def controls(t,b,events):
    host=b['key'] in ('host','please','stopped');im=controls_bg(host).copy();s=Surface(im)
    d=events['stop'] if host else events['disabled'];p=ease((t-d+1.63)/1.40);x,y=593+99*p,324+50*p
    if t>=events['stop']:
        s.rect(29,215,793,213,'#e8ecdf','#bac6b5',1.1,5)
        s.ell(51,242,38,38,'#c8d4ca');s.rect(63,254,14,14,TEAL,r=2)
        s.text(106,247,'Recording stopped',32,TEAL,'serif');s.text(53,322,'The meeting is still in progress.',21,'#566b61','book')
    else:cursor(s,x,y,.92);ring(s,x,y,t-d)
    if 0<=t-events['stop']<.35:ring(s,x,y,t-events['stop'],TEAL)
    return im


def pen_notes(t,b):
    im=NOTES.copy();s=paper_header(im,'Follow-up discussion')
    s.rect(29,188,791,235,'#fdf0cf','#c6b08a',1.2,5)
    s.label(52,214,'AFTER THE RECORDING STOPPED',RUST,13)
    text='Brain confirmed the double-click instruction.'
    q=ease((t-b['start']-.54)/1.1) if b['key']=='pen' else 0
    s.text(51,262,text[:round(len(text)*q)],26,INK,'book');edge(s,51,323,742)
    if q>0:pen(s,52+467*q,302,142,-26)
    s.text(52,372,'Minutes still open',19,TEAL,'italic')
    return im
