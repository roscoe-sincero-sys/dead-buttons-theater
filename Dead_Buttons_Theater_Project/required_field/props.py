"""Fictional payment support UI and the meeting's paper notes."""
import math
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,star,check,edge,pill,
                 INK,DARK,BERRY,RUST,PAPER,CREAM,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#58455b'
PANEL='#fbf4e9'
MUTED='#695c66'


def shell(who='Pinky',context='Customer support',url='support.example.test / payments'):
    im=Image.new('RGB',(px(W),px(H)),PANEL);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,18,12,None,CREAM,1.5,2);s.line([(16,24),(27,24)],CREAM,1.2)
    s.text(42,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-17,10,context,13,'#e6d9e1','sans','rt')
    s.rect(0,35,W,34,'#ebe3e4')
    for i,c in enumerate(('#a88b9b','#bda3aa','#cbb9be')):s.ell(16+13*i,48,7,7,c)
    padlock(s,77,45,'#807182');s.text(98,46,url,13,'#655769')
    edge(s,0,68,W,'#d6c9d5');return im


def heading(s,title,note):
    s.text(27,94,title,42,INK,'serif');s.text(30,149,note,18,MUTED,'book');edge(s,30,182,793)


def button(s,x,y,w,label,active):
    if active:
        s.rect(x,y,w,48,BLUE,r=5);s.text(x+w/2,y+14,label,19,CREAM,'bold','mt')
    else:
        s.rect(x,y,w,48,'#e7e2e4','#c9c0c7',1,5);padlock(s,x+15,y+16,'#9a8e98')
        s.text(x+w/2+4,y+14,label,19,'#847a83','bold','mt')


def ring(s,x,y,age,ink=RUST):
    if 0<=age<.37:
        r=5+52*age;s.ell(x-r,y-r,2*r,2*r,None,ink,2.2 if age<.21 else 1.1)


def upload(s):
    p=s.at(533,203)
    p.rect(0,0,288,160,'#eee9e2','#cec0c4',1.2,5)
    p.label(16,16,'ATTACHMENT','#645a66',12)
    p.rect(17,43,253,56,'#f9f2e6','#d2c5bd',1,4)
    p.label(27,51,'TEST-1042','#696169',10)
    p.text(27,70,'$1.00',17,INK,'serif')
    p.rect(147,58,106,28,'#e5dde0','#c8bfc4',1,3)
    p.text(200,65,'Pay Now',13,'#8a8085','bold','mt')
    p.ell(17,120,21,21,'#d5e5d5');check(p,22,125,11,TEAL,1.5)
    p.text(47,123,'Screenshot attached',16,TEAL,'bold')


@lru_cache(maxsize=1)
def report_base():
    im=shell();s=Surface(im)
    heading(s,'Report a payment problem','Problem: Pay Now is disabled on the customer account.')
    s.text(30,210,'Receipt number',22,INK,'bold');star(s,201,216,6.4,RUST,2.3)
    s.text(31,341,'Find this number in your payment confirmation email.',16,MUTED)
    upload(s);edge(s,30,394,791)
    return im


def report(t,b,events,blue):
    im=report_base().copy();s=Surface(im);typing=blue['start']-.16
    entered=typing<=t;complete=t>=typing+.52
    border=BLUE if entered else '#ba7c7e'
    s.rect(29,250,467,50,'#fffbef',border,1.6,4)
    if entered:
        v='STAFF-1042';count=min(len(v),max(0,int((t-typing)*23)))
        s.text(44,264,v[:count],22,INK,'mono')
        if not complete and int(t*5)%2:
            caret=s.tw(v[:count],22,'mono')+45;s.line([(caret,263),(caret,285)],BLUE,1.5)
    else:s.text(44,265,'Enter receipt number',18,'#8f818a')
    if not complete:s.text(31,312,'Receipt number is required.',16,RUST,'bold')
    else:
        check(s,32,312,14,TEAL,2)
        s.text(54,310,'Receipt entered',15,TEAL,'bold')
    button(s,615,418,206,'Submit report',complete)
    if b['key'] in ('screenshot','required'):
        click=events['disabled'];q=ease((t-click+.93)/.76);x,y=586+138*q,382+60*q
        ring(s,x,y,t-click);cursor(s,x,y,.91)
    elif b['key']=='receipt':
        q=ease((t-b['start']-.22)/.8);cursor(s,539-260*q,346-68*q,.91)
    elif entered:
        click=events['submitted'];q=ease((t-click+1.12)/.91);x,y=354+374*q,268+175*q
        ring(s,x,y,t-click,BLUE);cursor(s,x,y,.93)
    return im


@lru_cache(maxsize=1)
def inbox_panel():
    im=shell(context='Customer test inbox',url='mail.example.test / search');s=Surface(im)
    heading(s,'Payment confirmation email','Pinky’s customer test account')
    s.rect(29,213,793,54,'#eee8e6','#cbbcc5',1.05,4)
    s.ell(48,232,14,14,None,'#7a6474',1.8);s.line([(60,243),(67,249)],'#7a6474',2)
    s.text(81,230,'Payment confirmation',20,INK)
    s.rect(29,292,793,147,'#fffaf1','#d7c6c1',1,5)
    s.text(51,322,'No results',32,RUST,'serif');s.text(52,380,'A receipt is only sent after a successful payment.',19,MUTED,'book')
    return im


def ends(s,x,y,title,note,fill):
    s.rect(x,y,339,106,fill,'#b8a58f',1.2,5)
    s.text(x+19,y+18,title,29,INK,'serif');s.text(x+20,y+66,note,19,MUTED,'book')


LOOP_BG=grain(W,H,'#f0debd',669,1.6)


def loop(t,b):
    im=LOOP_BG.copy();s=Surface(im);s.rect(0,0,W,37,'#aa7468')
    s.track(25,13,'KUMAR’S READ OF THE FORM',13,CREAM,tracking=1.3)
    s.text(28,70,'To report that you can’t pay…',42,INK,'serif');edge(s,30,135,792,'#ba9f85',1.15)
    ends(s,30,241,'Report a problem','Receipt number required','#fff1d3')
    ends(s,483,241,'Make a payment','Payment button disabled','#f7ead5')
    q=ease((t-b['start']-.20)/1.23)
    x=201+472*q
    s.line([(201,230),(201,190),(x,190)],BERRY,2.6)
    if q>.86:
        s.line([(673,190),(673,230)],BERRY,2.6);s.poly([(665,219),(681,219),(673,234)],BERRY)
        s.text(437,162,'Need a receipt',19,BERRY,'bold','mt')
    r=ease((t-b['start']-1.95)/1.14);x=674-473*r
    if r>.01:
        s.line([(674,358),(674,407),(x,407)],TEAL,2.6)
    if r>.86:
        s.line([(201,407),(201,359)],TEAL,2.6);s.poly([(193,372),(209,372),(201,357)],TEAL)
        s.text(437,428,'Can’t make the payment',19,TEAL,'bold','mt')
    return im


@lru_cache(maxsize=1)
def staff_receipt():
    im=shell('Brain','Staff test receipt','payments.example.test / receipts');s=Surface(im)
    heading(s,'Payment receipt','Brain’s staff test account')
    s.rect(40,217,773,220,'#eef1e2','#b9c6b3',1.2,6)
    s.ell(62,240,61,61,'#dce9d6',TEAL,1);check(s,80,255,28,TEAL,3.4)
    s.text(147,248,'Test payment successful',30,TEAL,'serif')
    s.label(148,319,'RECEIPT NUMBER','#5d7064',12);s.text(146,351,'STAFF-1042',32,INK,'monob')
    s.text(771,360,'Invoice TEST-1042',17,MUTED,'mono','rt');return im


@lru_cache(maxsize=1)
def checked_bg():
    im=shell();s=Surface(im);heading(s,'Report result','Receipt checked: STAFF-1042')
    s.rect(30,218,791,164,'#e9eddf','#bbc5b3',1.2,6)
    s.ell(52,240,65,65,'#d9e6d4',TEAL,1.1);check(s,68,256,31,TEAL,3.6)
    s.text(139,241,'Payment successful',39,TEAL,'serif')
    s.text(140,312,'No ticket created.',26,RUST,'bold')
    s.text(30,425,'Report a problem with this form',19,BLUE,'bold');edge(s,30,449,282,BLUE,1.35)
    return im


def result(t,b,events):
    im=checked_bg().copy();s=Surface(im);click=events['feedback']
    if b['key']=='link':
        q=ease((t-click+.95)/.82);x,y=474-260*q,369+67*q
        ring(s,x,y,t-click,BLUE);cursor(s,x,y,.9)
    return im


@lru_cache(maxsize=1)
def feedback_base():
    im=shell(context='Form feedback',url='support.example.test / report-a-form');s=Surface(im)
    heading(s,'Report a problem with this form','Tell us which support ticket needs attention.')
    s.text(30,213,'Support ticket number',23,INK,'bold');star(s,278,218,6.4,RUST,2.25)
    s.rect(29,256,641,54,'#fffaf0','#ba7c7e',1.5,5);s.text(45,273,'Enter the ticket number',19,'#887b85')
    s.text(30,329,'Support ticket number is required.',17,RUST,'bold')
    edge(s,30,390,791);button(s,590,417,230,'Send feedback',False)
    return im


def feedback(t,b,events):
    im=feedback_base().copy();s=Surface(im);click=events['blocked']
    if b['key'] in ('link','ticket','original'):
        cursor(s,387,281,.89)
    elif b['key']=='wont':
        q=ease((t-click+.98)/.84);x,y=388+324*q,282+163*q
        cursor(s,x,y,.9);ring(s,x,y,t-click)
    else:
        q=ease((t-b['start'])/.48)
        if b['key']=='whole':q=1
        s.rect(7,3,181+45*q,29,None,GOLD,2.5,4)
        cursor(s,180,25,.88)
    return im


def minutes(t,b):
    im=LOOP_BG.copy();s=Surface(im)
    s.rect(0,0,W,39,'#d7b88a');s.track(28,13,'HARRY’S MEETING MINUTES',13,INK,tracking=1.3)
    s.text(31,73,'Payment bug report',45,INK,'serif');edge(s,31,144,787)
    s.rect(33,178,786,258,'#fff2d1','#c8b395',1.1,5)
    s.label(55,200,'OUTCOME','#796050',14)
    data='Unable to reproduce';n=max(0,int((t-b['start']-.21)*18))
    s.text(54,240,data if b['key']=='which' else data[:n] if b['key']=='unable' else '________________________',33,INK,'book')
    if b['key']=='which':
        star(s,404,256,7,RUST,2.6)
        for x,text in ((57,'The bug'),(367,'The report')):
            s.rect(x,336,22,22,None,'#938070',1.6,3);s.text(x+38,334,text,24,INK,'book')
        q=ease((t-b['start']-.32)/.7);cursor(s,69+304*q,351,.92)
    return im
