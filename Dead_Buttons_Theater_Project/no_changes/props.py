"""Fictional maintenance console, checkout, and Friday test records."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,receipt,spinner,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#536c61'
PANEL='#faf3e5'
MUTED='#636e65'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.4,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#e0eadf','sans','rt')
    return im


def heading(s,title,sub):
    s.text(27,74,title,40,INK,'serif');s.text(30,134,sub,18,MUTED,'book');edge(s,31,170,790)


def ring(s,x,y,age,color=RUST):
    if 0<=age<.37:
        r=6+52*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.4 if age<.19 else 1.1)


def button(s,x,y,w,label,enabled):
    if enabled:
        s.rect(x,y,w,48,BLUE,r=5);s.text(x+w/2,y+14,label,19,CREAM,'bold','mt')
    else:
        s.rect(x,y,w,48,'#e1e3da','#c0c5b9',1.1,5);padlock(s,x+17,y+16,'#929c8e')
        s.text(x+w/2+7,y+14,label,18,'#858f83','bold','mt')


@lru_cache(maxsize=1)
def maintenance_bg():
    im=shell('Pinky','Maintenance controls');s=Surface(im)
    heading(s,'Friday maintenance','Payments service · Scheduled 9:00–10:00 AM')
    s.rect(31,203,790,200,'#eeebdf','#c8c3ae',1.15,6)
    s.label(53,226,'WINDOW STATUS',TEAL,13);s.text(52,253,'Open',32,INK,'serif');edge(s,53,305,745)
    s.text(52,333,'Owner: Brain · Out of office',20,RUST,'book')
    s.text(32,439,'Only the owner can start maintenance.',17,MUTED,'book')
    button(s,573,420,248,'Start Maintenance',False)
    return im


def maintenance(t,b,events):
    im=maintenance_bg().copy();s=Surface(im)
    if b['key']=='grey':
        at=events['locked'];p=ease((t-at+.96)/.84);x,y=546+154*p,469-25*p;cursor(s,x,y,.91);ring(s,x,y,t-at)
    return im


@lru_cache(maxsize=1)
def invoice_bg():
    im=shell('Pinky','Customer test account');s=Surface(im)
    heading(s,'Pay this invoice','Customer account · Test mode')
    s.rect(30,203,378,220,'#f5ead2','#cfbc9b',1.15,6);s.label(52,226,'INVOICE TEST-1042',RUST,13)
    s.text(51,272,'$1.00',57,INK,'serif');s.text(52,372,'No real charge',16,MUTED,'book')
    s.rect(431,203,389,220,'#e8ede2','#bfc8b9',1.15,6);s.text(454,227,'Test payment',30,INK,'serif')
    s.text(455,282,'Amount due  ·  $1.00',18,MUTED,'book')
    return im


def pay(t,b,events):
    im=invoice_bg().copy();s=Surface(im);at=events['single_click'];in_progress=t>=at+.12
    if in_progress:
        spinner(s,475,351,t,12);s.text(500,342,'Processing…',21,TEAL,'bold')
        s.text(455,387,'One payment request sent',16,MUTED,'book')
    else:button(s,456,327,339,'Pay Now',True)
    if b['key']=='once' and not in_progress:
        p=ease((t-at+.86)/.78);x,y=532+111*p,409-58*p;cursor(s,x,y,.92);ring(s,x,y,t-at,TEAL)
    return im


def paid(t,b,events):
    im=shell('Pinky','Receipt');s=Surface(im)
    heading(s,'Payment confirmed','Customer account · Test mode')
    s.rect(31,199,789,227,'#e6eddb','#b7c7ab',1.15,6)
    s.ell(52,222,54,54,'#d0e2cc',TEAL,1.15);check(s,67,237,26,TEAL,3.15)
    s.text(125,230,'One dollar paid',31,TEAL,'serif');s.text(126,286,'One receipt issued',22,INK,'book')
    s.text(126,358,'No real charge',16,MUTED,'book')
    p=ease((t-events['receipt'])/.32);x=497+26*(1-p);y=220+21*(1-p)
    receipt(s,x,y,290,184,.96)
    return im


SHEET=grain(W,H,'#efdfbb',22521,1.67)


def metrics(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dcbe8b');s.track(27,14,'FRIDAY MAINTENANCE WINDOW',13,INK,tracking=1.47)
    s.text(28,77,'Six minutes later',43,INK,'serif');s.text(32,136,'9:06 AM',19,TEAL,'mono');edge(s,31,171,790)
    a,bx=50,798;s.rect(a,234,bx-a,42,'#8ab496','#7a9e85',1.08,5);s.text(74,247,'Payments available',19,INK,'bold')
    s.text(a,291,'9:00 AM',15,MUTED,'mono');s.text(bx,291,'9:06 AM',15,MUTED,'mono','rt')
    for i,(k,value) in enumerate([('DOWNTIME','0 minutes'),('MAINTENANCE ACTIONS','0')]):
        x=31+i*404;s.rect(x,336,386,107,'#e7eddb','#bac8b3',1.1,5)
        s.label(x+18,355,k,TEAL,12);s.text(x+18,384,value,29,INK,'serif')
    return im


def summary(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#d9bb88');s.track(27,14,'HARRY’S TEST NOTES',13,INK,tracking=1.49)
    s.text(27,75,'What changed?',43,INK,'serif');edge(s,32,148,787)
    for i,(k,v,c) in enumerate([('Maintenance started','No',RUST),('Payment test','Passed',TEAL),('Changes to the app','None',INK)]):
        y=187+i*82;s.rect(31,y,790,66,'#f8eecf','#c8b99c',1.1,5)
        s.text(51,y+21,k,23,INK,'book');s.text(795,y+19,v,22,c,'bold','rt')
    return im
