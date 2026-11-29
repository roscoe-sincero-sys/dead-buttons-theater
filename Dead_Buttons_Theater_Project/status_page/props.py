"""Fictional checkout, status preview, and outage draft for the episode."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,spinner,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#526b63'
PANEL='#faf3e5'
MUTED='#626f68'
MOCK_HOST='payments.example.test'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.45,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#deeadf','sans','rt')
    return im


def heading(s,title,sub):
    s.text(27,75,title,40,INK,'serif');s.text(30,134,sub,18,MUTED,'book');edge(s,30,169,792)


def browser(s,x,y,w,url):
    a=s.at(x,y);a.rect(0,0,w,34,'#e5e8dd');edge(a,0,33,w,'#c7ccbf')
    for i,color in enumerate(('#92a59a','#aabbad','#c2cdbe')):a.ell(15+i*12,14,6.5,6.5,color)
    padlock(a,66,10,'#6d8178');a.text(87,11,url,13,'#5c6e64')
    return a


def ring(s,x,y,age,ink=RUST):
    if 0<=age<.36:
        r=5+51*age;s.ell(x-r,y-r,2*r,2*r,None,ink,2.3 if age<.2 else 1.1)


@lru_cache(maxsize=1)
def timeout_page():
    im=shell('Pinky','Customer browser');s=Surface(im)
    browser(s,0,35,W,MOCK_HOST+'/invoice')
    s.rect(29,111,792,291,'#f1e6d7','#cabaa7',1.15,6)
    s.ell(53,142,64,64,'#e8d0bb','#bf977a',1.1);s.text(85,155,'!',28,RUST,'serif','mt')
    s.text(140,148,'Payments did not respond',40,INK,'serif')
    s.text(143,220,'Request timed out',24,RUST,'bold');edge(s,52,282,741)
    s.rect(51,314,182,48,'#e2e4d9','#b8c1b5',1.05,5);s.text(141,329,'Try again',18,INK,'bold','mt')
    s.text(778,363,'Customer view',15,MUTED,'book','rt')
    return im


@lru_cache(maxsize=1)
def chat_bg():
    im=shell('Brain','Meeting chat','#f0eadb');s=Surface(im)
    heading(s,'Meeting chat','Brain · Everyone')
    s.rect(30,201,790,198,'#fbf2df','#c8b8a0',1.15,6)
    s.ell(50,222,42,42,'#d9bda5','#b79a89',1.0);s.text(71,232,'B',20,INK,'bold','mt')
    s.text(106,229,'Brain',19,INK,'bold')
    return im


def chat(t,b,events):
    im=chat_bg().copy();s=Surface(im);at=events['paste']
    s.text(107,277,'Here’s the status page.',23,INK,'book')
    if t>=at:
        link='https://'+MOCK_HOST+'/status';s.text(106,335,link,19,BLUE,'mono');edge(s,106,360,s.tw(link,19,'mono'),BLUE,1.25)
        ring(s,779,238,t-at,TEAL)
    else:
        for i in range(3):s.ell(109+16*i,342,7,7,TEAL if int(t*4)%3==i else '#a7b7a5')
    return im


SHEET=grain(W,H,'#efdfba',26112,1.67)


def host(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dabd8c');s.track(27,14,'KUMAR’S ROUTE CHECK',13,INK,tracking=1.5)
    s.text(28,78,'Where both pages live',44,INK,'serif');edge(s,31,153,787)
    for i,(name,path) in enumerate([('Payments page','/invoice'),('Status page','/status')]):
        x=32+i*405;s.rect(x,188,385,105,'#f9eed2','#c8b696',1.2,5)
        s.text(x+19,207,name,25,INK,'serif');s.text(x+19,255,path,17,TEAL,'mono')
        m=x+192;s.line([(m,293),(m,329),(426,329)],'#8a9d81',2)
    s.line([(426,329),(426,357)],TEAL,2.2);s.poly([(419,350),(433,350),(426,361)],TEAL)
    s.rect(144,372,563,80,'#e3ead7','#afbfaa',1.15,5);s.label(165,388,'SHARED SERVER',TEAL,12)
    s.text(164,417,MOCK_HOST,20,INK,'mono')
    return im


@lru_cache(maxsize=1)
def live_bg():
    im=shell('Pinky','Customer browser');s=Surface(im)
    browser(s,0,35,W,MOCK_HOST+'/status')
    s.text(29,96,'Payments system status',42,INK,'serif');s.text(32,156,'Live site',19,MUTED,'book');edge(s,31,191,790)
    s.rect(31,225,791,188,'#eee8d8','#c7bda6',1.16,6)
    return im


def live(t,b,events):
    im=live_bg().copy();s=Surface(im)
    spinner(s,84,291,t,24,RUST,'#cdbb9f');s.text(133,263,'Checking status…',37,INK,'serif')
    s.text(135,328,'Waiting for a reply from the status page.',20,MUTED,'book')
    if b['key']=='checking':ring(s,774,155,t-events['open'],TEAL)
    return im


@lru_cache(maxsize=1)
def compare_bg():
    im=Image.new('RGB',(px(W),px(H)),'#d5d9cd');s=Surface(im)
    for i,(tag,url) in enumerate([('BRAIN’S LOCAL PREVIEW','localhost/status'),('PINKY’S LIVE PAGE',MOCK_HOST+'/status')]):
        x=433*i;a=s.at(x,0);a.rect(0,0,419,H,PANEL);a.rect(0,0,419,40,'#446651' if i==0 else '#675e51')
        a.track(15,14,tag,12,CREAM,tracking=1.12);browser(a,0,40,419,url)
        a.text(16,109,'Payments status',29,INK,'serif');edge(a,17,165,386)
        a.rect(15,203,388,196,'#e5eddb' if i==0 else '#f3e9d8','#c2c9b6' if i==0 else '#caba9f',1.1,5)
    a=s.at(0,0);a.ell(37,228,49,49,'#d0e1ca',TEAL,1.1);check(a,49,241,25,TEAL,3.0)
    a.text(37,296,'All systems',35,TEAL,'serif');a.text(37,339,'operational',35,TEAL,'serif')
    return im


def compare(t,b,events):
    im=compare_bg().copy();s=Surface(im);a=s.at(433,0)
    if t>=events['timeout']:
        a.ell(38,228,48,48,'#e6cfb8','#c49f82',1.1);a.text(62,238,'!',25,RUST,'serif','mt')
        a.text(36,295,'No response',35,RUST,'serif');a.text(37,351,'Live request timed out.',18,MUTED,'book')
    else:
        spinner(a,61,251,t,22,RUST,'#c7b497');a.text(36,297,'Checking…',36,INK,'serif');a.text(37,350,'Waiting for the server.',18,MUTED,'book')
    return im


@lru_cache(maxsize=1)
def draft_bg():
    im=shell('Harry','Outage notification');s=Surface(im)
    heading(s,'Outage email','Draft update for payments customers')
    s.rect(29,193,793,200,'#faf0d9','#ccb99c',1.15,5)
    s.label(49,215,'SUBJECT',MUTED,12);s.text(49,244,'Payments outage',26,INK,'serif');edge(s,49,291,748)
    s.text(50,322,'We’re investigating reports that payments are unavailable.',19,INK,'book')
    s.rect(614,420,208,47,'#e3e0d2','#c4bcaa',1.15,5);padlock(s,632,435,'#99907f');s.text(725,435,'Send update',17,'#887f72','bold','mt')
    return im


def draft(t,b,events):
    im=draft_bg().copy();s=Surface(im)
    if b['key'] in ('status','tag'):
        spinner(s,46,447,t,9,RUST,'#c5b69b');s.text(66,439,'Status check: Checking…',17,RUST,'bold')
    else:
        s.text(32,439,'Waiting for status confirmation',17,MUTED,'book')
    at=events['attempt'] if b['key']=='grey' else events['retry'];p=ease((t-at+.92)/.81)
    if b['key'] in ('grey','unlocks','tag'):
        x,y=563+161*p,466-23*p;cursor(s,x,y,.91);ring(s,x,y,t-at)
    return im
