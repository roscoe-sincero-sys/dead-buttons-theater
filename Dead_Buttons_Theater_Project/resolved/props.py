"""Fictional payment, ticket and reporting views for the episode."""
from functools import lru_cache
import math
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,check,status,rule,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,RULE)

W,H=852,497
NAV='#5a4b46'
PANEL='#fbf4e7'
ACTIVE='#3c6959'
SUBTLE='#73665d'


def shell(who,context):
    im=Image.new('RGB',(px(W),px(H)),PANEL);s=Surface(im)
    s.rect(0,0,W,35,NAV)
    s.rect(12,9,18,13,None,CREAM,1.5,2);s.line([(16,25),(26,25)],CREAM,1.2)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-15,11,context,13,'#e6d8cd','sans','rt')
    return im


def browser(s,w,address):
    s.rect(0,0,w,36,'#e7e0d6')
    for i,c in enumerate(('#9c8981','#b7a295','#cab9a7')):s.ell(15+i*13,15,7,7,c)
    padlock(s,77,12,'#766562');s.text(98,11,address,14,'#615756')
    rule(s,0,35,w,'#cfc2b2')


def paymark(s,x,y):
    s.rect(x,y,29,28,'#4e5a54',r=4)
    for i,h in enumerate((8,13,17)):s.rect(x+6+i*6,y+21-h,3,h,'#f0d19d')
    s.text(x+38,y+4,'Payments',21,INK,'bold')


def ring(s,x,y,age,color=RUST):
    if 0<=age<.40:
        r=6+50*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.2 if age<.23 else 1.0)


def button(s,x,y,w,label,enabled=True):
    if enabled:
        s.rect(x,y,w,50,ACTIVE,r=5);s.text(x+w/2,y+15,label,20,CREAM,'bold','mt')
    else:
        s.rect(x,y,w,50,'#e4e1db','#cac5bc',1,5);padlock(s,x+16,y+17,'#908980')
        s.text(x+w/2+5,y+15,label,20,'#858076','bold','mt')


@lru_cache(maxsize=1)
def license_receipt():
    im=shell('Brain','License renewal');s=Surface(im,0,35);browser(s,W,'accounts.example.test / renewal')
    paymark(s,27,61);s.text(819,65,'Account owner: Brain',16,SUBTLE,'sans','rt');rule(s,28,107,792)
    s.rect(27,145,798,258,'#edf0e0','#b5c4ad',1.2,6)
    s.ell(54,183,81,81,'#d1e2ca',TEAL,1.2);check(s,74,205,40,TEAL,5)
    s.text(160,185,'License renewed',48,TEAL,'serif');s.text(161,252,'Annual license for the payments app',22,'#4e685c','book')
    status(s,161,314,'ACTIVE','#cfe3cc',TEAL);s.text(252,319,'Renewal signed by Brain',17,'#516b5d')
    return im


def invoice_panel(s,x,y,w,kind,compact=False):
    staff=kind=='Staff';p=s.at(x,y);brand_x=20 if compact else 28
    paymark(p,brand_x,15)
    if compact:
        p.label(22,58,f'{kind.upper()} TEST ACCOUNT','#685e53',12)
        rule(p,21,85,w-42)
        box=(20,111,w-40,153)
    else:
        p.label(w-23-150,23,f'{kind.upper()} TEST ACCOUNT','#685e53',12)
        rule(p,28,61,w-56)
        box=(27,99,386,241)
    xx,yy,bw,bh=box
    p.rect(xx,yy,bw,bh,'#f9f0dd','#d0bea4',1.2,6)
    p.label(xx+19,yy+20,'INVOICE TEST-1042','#7b624a',13)
    p.text(xx+18,yy+(57 if compact else 69),'$1.00',37 if compact else 51,INK,'serif')
    p.text(xx+19,yy+(113 if compact else 151),'Test invoice',17,'#6c6458','book')
    if not compact:
        rule(p,xx+19,yy+198,bw-37)
        p.text(xx+19,yy+213,'No real charge',14,'#7a6e5d')
    return p,staff


@lru_cache(maxsize=4)
def payment_base(kind,success=False):
    person='Brain' if kind=='Staff' else 'Pinky';im=shell(person,'Payment test');s=Surface(im,0,35)
    browser(s,W,'payments.example.test / invoice')
    p,staff=invoice_panel(s,0,50,W,kind)
    p.rect(446,99,379,241,'#f3ede1','#cbbda8',1.2,6)
    p.text(467,124,'Test payment',27,INK,'serif')
    p.text(467,174,'Amount due  ·  $1.00',19,SUBTLE)
    if success:
        p.rect(466,241,338,50,'#d8e5d1','#aabd9f',1.05,5);check(p,483,258,18,TEAL,2.4)
        p.text(516,257,'Test payment accepted',20,TEAL,'bold')
    else:button(p,466,241,338,'Pay Now',staff)
    p.text(469,314,'Test mode',14,'#6e6558','mono')
    return im


def payment(t,b,events):
    staff=b['key']=='worked';click=events['staff_pay' if staff else 'customer_pay']
    im=payment_base('Staff' if staff else 'Customer',staff and t>=click+.09).copy();s=Surface(im)
    approach=ease((t-click+.96)/.83)
    x=525+103*approach;y=404-51*approach
    if not staff and b['key']=='this':x,y=628,353
    cursor(s,x,y,.91);ring(s,x,y,t-click,TEAL if staff else RUST)
    if not staff and .13<t-click<2.15:
        c=s.at(507,282);c.rect(3,4,298,34,'#dbcab1',r=4)
        c.rect(0,0,298,34,NAV,r=4);c.text(148,9,'Unavailable for customer accounts',16,CREAM,'bold','mt')
    return im


@lru_cache(maxsize=1)
def side_by_side():
    im=Image.new('RGB',(px(W),px(H)),'#ddd1bd');s=Surface(im)
    for x,kind,c in [(0,'Staff','#436651'),(432,'Customer','#736154')]:
        p=s.at(x,0);p.rect(0,0,420,H,PANEL);p.rect(0,0,420,41,c)
        p.track(18,14,kind.upper()+' VIEW',13,CREAM,tracking=1.1)
        a,staff=invoice_panel(p,0,52,420,kind,True)
        button(a,21,295,377,'Pay Now',staff)
        p.label(22,440,'SAME PAGE  /  SAME INVOICE','#705f51',12)
    return im


def comparison(t,b):
    im=side_by_side().copy();s=Surface(im);q=ease((t-b['captions'][1][0])/.52)
    if q>.01:check(s,370,362,17,CREAM,2.1)
    if q>.5:
        s.rect(458,346,375,50,None,'#9c7267',1.6,4)
        cursor(s,674,373,.84)
    return im


NOTEPAD=grain(W,H,'#f0e0ba',5241,1.5)


def notes(t,b):
    im=NOTEPAD.copy();s=Surface(im)
    s.rect(0,0,W,40,'#dbbc88');s.track(27,14,'HARRY’S MEETING MINUTES',13,INK,tracking=1.3)
    s.text(32,76,'Payment test',45,INK,'serif');rule(s,33,150,783,'#b9a581',1.2)
    s.rect(35,181,779,241,'#fbefd0','#c8b393',1.4,5)
    s.label(58,208,'TESTED BY','#755e49',13);s.text(58,241,'Brain · Staff account',29,INK,'book');rule(s,56,295,733)
    s.label(57,318,'RESULT','#755e49',13)
    text='Works for Brain.';p=max(0,round((t-b['start']-.34)*18))
    s.text(55,352,text[:p],32,RUST,'italic');return im


@lru_cache(maxsize=5)
def ticket_base(state,editor):
    im=shell(editor,'Issue tracker');s=Surface(im,0,35);browser(s,W,'incidents.example.test / PAY-86')
    status(s,30,62,'CLOSED' if state=='closed' else 'OPEN','#dde8d6' if state=='closed' else '#f1decb',TEAL if state=='closed' else RUST)
    s.label(735,69,'PAY-86',SUBTLE,13);s.text(27,111,'Customers can’t pay',44,INK,'serif')
    s.text(31,174,'Owner: Brain',18,SUBTLE,'bold');rule(s,30,213,789)
    s.label(31,241,'DESCRIPTION',SUBTLE,13)
    s.text(31,270,'Pay Now is unavailable to customers.',23,INK,'book')
    s.label(31,328,'RESOLUTION',SUBTLE,13)
    if state in ('ready','closed'):s.text(31,358,'License renewed',24,TEAL,'book')
    else:s.text(31,358,'—',24,SUBTLE,'book')
    if state=='closed':
        button(s,553,383,267,'Reopen ticket',editor=='Brain')
    else:button(s,553,383,267,'Close ticket',editor=='Brain')
    return im


def ticket(t,b,events):
    key=b['key'];closed=t>=events['closed'];owner=key=='done'
    editor='Pinky' if key in ('reopen','ahead','grey_reopen') else 'Brain' if owner else 'Harry'
    ready=key in ('owner','done') or (key=='close' and t>b['start']+1.15)
    stage='closed' if closed else 'ready' if ready else 'open'
    im=ticket_base(stage,editor).copy();s=Surface(im)
    if key=='title':
        q=ease((t-b['start']-.45)/.78)
        s.line([(28,195),(29+361*q,195)],RUST,2.3)
    if key in ('owner','done','reopen','ahead','grey_reopen'):
        at=events['reopen'] if editor=='Pinky' else events['closed'];q=ease((t-at+1.27)/1.08)
        x,y=433+258*q,452-18*q
        cursor(s,x,y,.96);ring(s,x,y,t-at,TEAL if owner else RUST)
        if editor=='Pinky' and .16<t-at<3.8:
            c=s.at(505,367);c.rect(2,4,314,35,'#d7c8b8',r=4);c.rect(0,0,314,35,NAV,r=4)
            c.text(157,10,'Only Brain can reopen this ticket',16,CREAM,'bold','mt')
    return im


@lru_cache(maxsize=1)
def dashboard_bg():
    im=shell('Harry','Payments dashboard');s=Surface(im,0,35);browser(s,W,'reports.example.test / payments')
    s.text(29,66,'Payments dashboard',42,INK,'serif');s.text(31,130,'October 15  ·  This morning',18,SUBTLE,'book')
    rule(s,29,168,792)
    for i,(title,subtitle) in enumerate([('Open payment tickets','Issue tracker'),('Customer payments','Successful payments only')]):
        x=29+403*i;fill=('#e9eee0','#f5e9dc')[i]
        s.rect(x,196,387,221,fill,'#c6bba8',1,6)
        s.text(x+18,219,title,25,INK,'serif')
        s.text(x+19,382,subtitle,14,SUBTLE,'book')
        rule(s,x+19,368,346,'#d3c5b2')
    return im


def dashboard(t,b,events):
    im=dashboard_bg().copy();s=Surface(im,0,35)
    fade=t-events['dashboard']
    for i in range(2):
        x=61+403*i
        symbol='—' if 0<=fade<.33 else '0'
        s.text(x,270,symbol,81,INK if i==0 else RUST,'narrow')
    if b['key'] in ('green','which_zero'):
        q=ease((t-b['start']-.2)/.7)
        x=(105+400*q) if b['key']=='which_zero' else (375-269*q)
        cursor(s,x,337,.94)
    return im
