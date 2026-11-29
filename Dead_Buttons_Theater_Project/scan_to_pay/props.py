"""Fictional scan, print, and payment screens for the episode."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,phone,code,URL,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#5f576d'
PANEL='#faf2e5'
MUTED='#6b6470'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.4,2);s.line([(17,24),(27,24)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#e9dfea','sans','rt')
    return im


def heading(s,title,sub):
    s.text(28,74,title,41,INK,'serif');s.text(31,133,sub,18,MUTED,'book');edge(s,31,169,789)


def loop_arrow(s,x,y,w,color=TEAL):
    s.line([(x,y),(x+w,y)],color,2.55);s.poly([(x+w-13,y-7),(x+w,y),(x+w-13,y+7)],color)


def ring(s,x,y,age,ink=TEAL):
    if 0<=age<.35:
        r=6+53*age;s.ell(x-r,y-r,2*r,2*r,None,ink,2.35 if age<.2 else 1.1)


@lru_cache(maxsize=2)
def mobile_bg(large):
    im=shell('Pinky','Customer account','#e9e1df');s=Surface(im)
    phone(s,88,68,1.01,large)
    s.text(363,78,'Mobile payment',41,INK,'serif');s.text(366,139,'Customer account · Test mode',18,MUTED,'book');edge(s,366,180,454)
    s.rect(365,208,454,200,'#f8eedc','#c8b9ad',1.15,6)
    s.label(386,230,'INVOICE TEST-1042',RUST,13);s.text(386,264,'$1.00 due',37,INK,'serif')
    s.text(387,334,'Scan the code to pay.',21,MUTED,'book')
    return im


def mobile(t,b,events):
    large=b['key'] in ('opened','bigger','paper')
    im=mobile_bg(large).copy();s=Surface(im)
    if b['key'] in ('share','sharing'):
        p=ease((t-b['start']+.08)/.38);s.rect(5,3,184+40*p,29,None,GOLD,2.4,4);cursor(s,205,24,.86)
    if b['key']=='screenshot':
        at=events['capture'];age=t-at
        if age<0:s.text(385,373,'Capture the phone screen',16,TEAL,'bold')
        elif age<.095:s.rect(96,76,199,365,'#fff9ec',r=12)
        else:
            s.rect(366,355,452,51,'#e4ecd9','#bccab3',1.1,4)
            s.text(387,369,'Link detected in screenshot',17,TEAL,'bold');cursor(s,767,376,.82)
            ring(s,768,378,t-events['link'])
    if large:
        chip(s,385,362,'SAME PAGE','#e8ddc5',RUST)
    if b['key']=='paper' and t<events['paper_scan']+.35:
        ring(s,198,297,t-events['paper_scan'])
    return im


SHEET=grain(W,H,'#efdfbc',22505,1.67)


def page(s,x,y,w,h,label,small=False):
    a=s.at(x,y);a.rect(5,6,w,h,'#c6ad88',r=5);a.rect(0,0,w,h,'#fff3dc','#a68e73',1.35,5)
    a.label(15,13,label,RUST,11)
    a.text(14,43,'Scan to pay',26,INK,'serif');q=min(w-40,h-108,127 if small else 152)
    code(a,w/2-q/2,79,q)
    a.text(w/2,h-30,'Invoice TEST-1042',13,MUTED,'book','mt')
    return a


def loop(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#ddbf92');s.track(27,14,'KUMAR’S LINK CHECK',13,INK,tracking=1.5)
    s.text(28,77,'Where the code sends you',43,INK,'serif');edge(s,31,151,790)
    page(s,69,179,246,254,'BEFORE SCANNING',True)
    page(s,535,179,246,254,'AFTER SCANNING')
    q=ease((t-b['start']-.34)/.68);loop_arrow(s,331,298,185*q)
    if q>.3:s.text(424,320,'Same page',19,TEAL,'bold','mt')
    s.text(31,463,'Destination: '+URL.removeprefix('https://'),15,MUTED,'mono')
    return im


@lru_cache(maxsize=1)
def preview_bg():
    im=shell('Pinky','Print preview','#ebe1dc');s=Surface(im)
    s.text(29,73,'Print preview',41,INK,'serif');s.text(31,133,'Mobile payments · One page',18,MUTED,'book');edge(s,30,169,792)
    page(s,51,185,250,266,'PAPERLESS PAYMENTS')
    s.rect(344,205,477,206,'#f7ecda','#c8b8ac',1.16,6)
    s.label(368,225,'OFFICE PRINTER',RUST,13);s.text(368,261,'1 page',29,INK,'serif');s.text(370,309,'Print charge: $0.10',18,MUTED,'book')
    s.rect(626,342,169,45,BLUE,r=5);s.text(711,355,'Print',19,CREAM,'bold','mt')
    return im


def preview(t,b,events):
    im=preview_bg().copy();s=Surface(im)
    if b['key']=='coming':
        at=events['print'];p=ease((t-at+.88)/.70);x,y=552+164*p,418-53*p
        cursor(s,x,y,.91);ring(s,x,y,t-at)
    return im


@lru_cache(maxsize=1)
def paper_piece():
    im=Image.new('RGB',(px(276),px(181)),'#fff4da');s=Surface(im)
    s.rect(0,0,276,181,'#fff4da','#a88d6f',1.2,3)
    s.label(13,14,'SCAN TO PAY',RUST,12);s.text(13,50,'Test invoice',21,INK,'serif');s.text(14,84,'$1.00 due',17,MUTED,'book')
    code(s,157,20,104);edge(s,13,133,245,'#cbb396');s.text(15,149,'Printed copy',16,INK,'book')
    return im


def printer(t,b,events):
    im=SHEET.copy();s=Surface(im);s.rect(0,0,W,41,'#d9bc90');s.track(27,14,'OFFICE PRINTER',14,INK,tracking=1.5)
    s.text(28,74,'One page',43,INK,'serif');edge(s,31,148,788)
    s.poly([(215,212),(242,180),(639,180),(668,212),(658,343),(220,343)],'#776575',INK,2.0)
    s.rect(222,205,442,137,'#bab0ae',INK,1.6,9)
    s.rect(257,223,213,30,'#6d7a70',INK,1.3,4);s.text(277,230,'Job: Scan to pay',17,CREAM,'mono')
    s.ell(617,225,14,14,'#c3d3ab',TEAL,1.4)
    s.rect(288,276,305,21,'#433747',INK,1.25,5)
    p=ease((t-events['print_done']+.67)/.66);height=px(181*p)
    if height>0:s.asset(paper_piece().crop((0,0,px(276),height)),302,288)
    s.text(36,384,'Printing…' if t<events['print_done'] else 'Print complete',20,TEAL,'bold')
    return im


def charges(t,b,events):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#ddbf90');s.track(28,14,'HARRY’S PAYMENT NOTES',13,INK,tracking=1.5)
    s.text(27,76,'Did anything go through?',43,INK,'serif');edge(s,30,150,790)
    for i,(k,text,money,color,bg) in enumerate([('PAYMENTS PORTAL','Invoice unpaid','$0.00',RUST,'#f1e5d5'),('OFFICE PRINTER','Page printed','$0.10',TEAL,'#e8edda')]):
        x=31+i*402;s.rect(x,201,389,213,bg,'#c8baa6',1.1,5)
        s.label(x+19,223,k,color,12);s.text(x+18,260,text,27,INK,'serif');edge(s,x+17,318,354)
        if i==0 or t>=events['charge']:
            s.text(x+18,340,money,35,color,'serif')
            if i==1:check(s,x+335,352,22,TEAL,2.7)
    return im
