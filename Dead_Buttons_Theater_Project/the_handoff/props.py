"""Fictional document access, console permissions, and calendar controls."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#526879'
PANEL='#faf2e4'
MUTED='#626c71'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.4,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#e0e8eb','sans','rt')
    return im


def heading(s,title,sub):
    s.text(27,74,title,40,INK,'serif');s.text(30,135,sub,18,MUTED,'book');edge(s,31,170,790)


def ring(s,x,y,age,color=RUST):
    if 0<=age<.37:
        r=6+52*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.4 if age<.19 else 1.1)


def button(s,x,y,w,text,enabled=True):
    if enabled:
        s.rect(x,y,w,48,BLUE,r=5);s.text(x+w/2,y+14,text,18,CREAM,'bold','mt')
    else:
        s.rect(x,y,w,48,'#e5e2da','#c9c1b7',1.1,5);padlock(s,x+17,y+16,'#9c9186')
        s.text(x+w/2+8,y+14,text,18,'#8b8279','bold','mt')


@lru_cache(maxsize=1)
def request_bg():
    im=shell('Pinky','Document viewer');s=Surface(im)
    heading(s,'Friday maintenance handoff','Document owner: Brain')
    s.rect(32,198,789,220,'#f3ebdb','#c8baab',1.15,6)
    return im


def request(t,b,events):
    im=request_bg().copy();s=Surface(im);at=events['request']
    s.ell(53,221,53,53,'#dfe6d6' if t>=at else '#e7dbca')
    if t>=at:
        check(s,68,236,24,TEAL,2.9);s.text(133,225,'Request sent',36,TEAL,'serif')
        s.text(135,290,'Waiting for Brain’s approval.',20,MUTED,'book')
    else:
        padlock(s,70,239,'#8e8175');s.text(134,226,'You need access',35,INK,'serif')
        s.text(136,289,'Request permission to view this document.',20,MUTED,'book')
        button(s,552,344,245,'Request access')
    if b['key']=='blue':
        q=ease((t-at+.81)/.71);x,y=526+148*q,419-49*q;cursor(s,x,y,.9);ring(s,x,y,t-at,TEAL)
    return im


@lru_cache(maxsize=1)
def approve_bg():
    im=shell('Brain','Document access');s=Surface(im)
    heading(s,'Approve access request','Friday maintenance handoff')
    s.rect(32,204,789,218,'#e8ecdF','#bbc8b4',1.1,6)
    s.label(52,227,'REQUESTER',TEAL,13);s.text(51,256,'Pinky',30,INK,'serif')
    s.label(52,318,'PERMISSION',TEAL,13);s.text(51,345,'View document',24,INK,'book')
    return im


def approve(t,b,events):
    im=approve_bg().copy();s=Surface(im);at=events['approve']
    if t>=at:
        s.ell(581,347,38,38,'#d0e3cd',TEAL,1.1);check(s,591,357,18,TEAL,2.3)
        s.text(637,357,'Approved',18,TEAL,'bold')
    else:button(s,568,344,229,'Approve access')
    p=ease((t-at+.80)/.70);x,y=539+145*p,423-52*p;cursor(s,x,y,.90);ring(s,x,y,t-at,TEAL)
    return im


SHEET=grain(W,H,'#efdfbb',31705,1.69)


def notes(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dbbd8b');s.track(28,14,'BRAIN’S HANDOFF DOCUMENT',13,INK,tracking=1.5)
    s.text(29,76,'Friday maintenance',43,INK,'serif');edge(s,31,151,790)
    visible=(b['key']=='step_two' or b['key']=='in_handoff')
    for i,(label,detail) in enumerate([('Open the admin console','Use the maintenance controls.'),('Contact the owner','If there’s a problem, contact Brain.')]):
        if i==1 and not visible:continue
        y=194+i*118;s.rect(32,y,789,102,'#fbefd0','#c9b89b',1.15,5)
        s.label(51,y+16,f'STEP {i+1}',RUST,13);s.text(153,y+16,label,28,INK,'serif');s.text(154,y+60,detail,18,MUTED,'book')
        if i==1 and b['key']=='step_two':
            q=ease((t-b['start']-.38)/.68);edge(s,153,y+48,226*q,RUST,2.15)
    s.text(33,452,'Document access: Viewer',17,TEAL,'bold')
    return im


@lru_cache(maxsize=1)
def console_bg():
    im=shell('Pinky','Maintenance portal');s=Surface(im)
    heading(s,'Maintenance admin console','Payments service · Friday 9:00–10:00 AM')
    s.rect(31,202,789,214,'#ece9df','#c8c2b5',1.1,6)
    s.label(53,225,'SIGNED IN AS',MUTED,13);s.text(51,254,'Pinky',31,INK,'serif')
    s.text(52,333,'Only the maintenance owner can open the console.',18,MUTED,'book')
    button(s,576,345,221,'Open console',False)
    return im


def console(t,b,events):
    im=console_bg().copy();s=Surface(im);at=events['console']
    p=ease((t-at+.27)/.25);x,y=544+150*p,419-48*p;cursor(s,x,y,.92);ring(s,x,y,t-at)
    return im


@lru_cache(maxsize=1)
def panel_bg():
    im=shell('Pinky','Maintenance access');s=Surface(im)
    heading(s,'Maintenance access','Permissions for the Friday window')
    for i,(label,value,c) in enumerate([('Owner','Brain',TEAL),('Backup','None assigned',RUST)]):
        y=194+i*105;s.rect(31,y,789,88,'#f2eadc','#c9bcac',1.05,5)
        s.label(53,y+15,label.upper(),MUTED,12);s.text(52,y+43,value,25,c,'serif')
    s.text(32,433,'Only the owner can add a backup.',17,MUTED,'book');button(s,573,417,246,'Add Backup',False)
    return im


def panel(t,b,events):
    im=panel_bg().copy();s=Surface(im);at=events['backup']
    if b['key'] in ('add','also'):
        q=ease((t-at+1.01)/.91);x,y=548+152*q,475-34*q;cursor(s,x,y,.90);ring(s,x,y,t-at)
    return im


@lru_cache(maxsize=1)
def out_of_office():
    im=shell('Brain','Calendar availability');s=Surface(im)
    heading(s,'Brain’s availability','Friday maintenance · 9:00–10:00 AM')
    s.rect(31,204,789,207,'#f3e6d3','#cdbba6',1.14,6)
    s.label(53,228,'FRIDAY',RUST,13);s.text(52,267,'Out of office',42,RUST,'serif')
    s.text(55,347,'Back Monday',21,INK,'book')
    return im


@lru_cache(maxsize=1)
def calendar_bg():
    im=shell('Harry','Payments calendar');s=Surface(im)
    heading(s,'Friday maintenance','9:00–10:00 AM · Repeats weekly')
    s.rect(32,201,788,193,'#f5ecda','#cbbfa9',1.15,6)
    s.label(54,222,'EVENT OWNER',MUTED,12);s.text(53,253,'Brain',32,INK,'serif')
    s.text(54,322,'Current status: Scheduled',17,TEAL,'bold')
    s.text(30,438,'Only the owner can cancel this event.',17,MUTED,'book')
    button(s,568,421,252,'Cancel event',False)
    return im


def calendar(t,b,events):
    im=calendar_bg().copy();s=Surface(im);at=events['cancel']
    q=ease((t-at+1.13)/.96);x,y=547+152*q,477-32*q;cursor(s,x,y,.91);ring(s,x,y,t-at)
    return im
