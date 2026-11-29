"""Readable fictional support screens, calendar and meeting notes."""
from functools import lru_cache
import math
from PIL import Image
from art import (Surface, px, ease, grain, cursor, padlock, bell, check, envelope,
                 NAVY, DARK, BLUE, BLUE_LIGHT, RULE, PAPER, CREAM, RUST, SALMON, GOLD, TEAL, MINT)

W,H=852,497


def window(s,title,when=None):
    s.rect(0,0,W,36,'#385a70')
    s.rect(13,10,18,12,None,CREAM,1.5,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(44,11,title,15,CREAM,'bold')
    if when:s.text(832,11,when,13,'#d4e2dc','sans','rt')


def ring(s,x,y,age,ink=RUST):
    if 0<=age<.36:
        r=6+51*age;s.ell(x-r,y-r,r*2,r*2,None,ink,2.5 if age<.20 else 1.1)


def heading(s,kicker,headline,detail=None):
    s.track(33,64,kicker,13,'#47677a',tracking=1.1);s.text(30,96,headline,41,NAVY,'serif')
    if detail:s.text(34,154,detail,18,'#4d6571')
    s.line([(32,191),(817,191)],'#cdc7b8',1)


@lru_cache(maxsize=1)
def support_bg():
    im=Image.new('RGB',(px(W),px(H)),'#faf4e8');s=Surface(im)
    window(s,'Brain is presenting','Vendor support')
    heading(s,'PAYMENTS ACCOUNT','License renewal','Account owner: Brain')
    return im


def chat_header(s,sender,top,color):
    s.ell(34,top,30,30,color)
    if sender=='Support':envelope(s,39,top+8,19,13,'#d8e8de',NAVY)
    else:s.text(49,top+8,'B',15,CREAM,'bold','mt')
    s.label(77,top+7,sender.upper(),color,14)


def opening(b,t,open_click):
    im=support_bg().copy();s=Surface(im)
    chat_header(s,'Brain',216,RUST)
    messages=['The license expired.','Where were the renewal reminders?']
    s.rect(77,256,717,118,'#fffaf1','#d4c7b2',1,7)
    s.text(94,277,messages[0],23,NAVY,'book')
    part=int(max(0,(t-b['start']-.13)*31));s.text(94,315,messages[1][:part],23,NAVY,'book')
    s.rect(692,416,103,39,BLUE,r=4);s.text(741,427,'Send',17,CREAM,'bold','mt')
    if t>open_click-.65:
        p=ease((t-(open_click-.65))/.53);x=490+261*p;y=398+37*p
        ring(s,x,y,t-open_click,TEAL);cursor(s,x,y,.87)
    return im


def notices(b,t,count_start,reply_start):
    im=support_bg().copy();s=Surface(im)
    chat_header(s,'Support',217,TEAL)
    if t<reply_start:
        line='I found three renewal emails.' if t<count_start+5.40 else 'All notices went to the account owner.'
    else:line='We also received your reply.' if t>reply_start+1.75 else 'The account owner.'
    s.text(77,256,line,24,NAVY,'book')
    for i,(lead,date,delay) in enumerate([('30 DAYS BEFORE','Sep 13',1.18),('14 DAYS BEFORE','Sep 29',2.30),('1 DAY BEFORE','Oct 12',3.78)]):
        age=t-count_start-delay
        if age<0:continue
        x=33+i*266;y=316+20*(1-ease(age/.32))
        s.rect(x,y,252,131,'#eaf0e2','#aebdaf',1,5)
        envelope(s,x+15,y+14,25,17,'#e7ce9d','#455a5a')
        s.label(x+52,y+17,lead,'#44695f',12);s.text(x+16,y+57,date,30,NAVY,'serif')
        s.text(x+18,y+101,'Sent to Brain',15,'#536d63')
    return im


QUOTE_BG=grain(W,H,'#f1dfb9',2409,1.85)


def reply_mail(t,b):
    im=QUOTE_BG.copy();s=Surface(im)
    window(s,'Brain is presenting','Support transcript')
    s.rect(43,78,772,366,'#c8b28e',r=6);s.rect(37,72,772,366,'#fff7e8','#a39078',1.3,6)
    s.rect(38,73,770,42,'#d9c397',r=5);s.label(56,90,'REPLY SAVED BY SUPPORT',NAVY,13)
    s.text(56,134,'Re: Annual license renewal',36,NAVY,'serif')
    s.text(58,193,'From: Brain',18,'#526979','bold');s.text(778,192,'Oct 12',18,'#526979','mono','rt')
    s.line([(56,228),(778,228)],'#d9c8ad',1.25)
    lines=['“Please stop emailing me.','Kumar put it on my calendar.”']
    for i,(line,caption) in enumerate(zip(lines,b['captions'])):
        st=caption[0];progress=ease((t-st)/.70)
        length=min(len(line),round(len(line)*progress));s.text(63,269+48*i,line[:length],33,RUST,'italic')
    return im


@lru_cache(maxsize=1)
def grid_base():
    im=grain(W,H,'#e8eddd',5501,1.35);s=Surface(im)
    s.rect(0,0,W,38,'#426e63');bell(s,12,7,'#f1d391',.91);s.label(47,14,'KUMAR’S CALENDAR INVITE',CREAM,13)
    s.text(29,66,'Renew payments license',39,NAVY,'serif');s.text(31,122,'Daily reminders  ·  Sep 22–Oct 12',20,'#466d60','book')
    for col,day in enumerate(['TUE','WED','THU','FRI','SAT','SUN','MON']):s.label(42+col*114,171,day,'#547568',13)
    for i in range(21):
        col=i%7;row=i//7;x=30+col*114;y=197+row*77;d=22+i if i<9 else i-8
        s.rect(x,y,104,67,'#f3f3e8','#b9c8b3',1.05,4)
        s.text(x+11,y+11,str(d),23,NAVY,'bold')
        if i in [0,9]:s.label(x+51,y+13,'SEP' if i==0 else 'OCT','#6d8370',11)
    return im


def calendar(t,b):
    im=grid_base().copy();s=Surface(im);elapsed=t-b['start'];count=min(21,max(0,int((elapsed-.48)*11)))
    for i in range(count):
        x=30+(i%7)*114;y=197+(i//7)*77
        s.ell(x+69,y+34,25,25,'#c8ddbf');bell(s,x+72,y+39,'#4b765e',.65)
    s.text(31,450,f'{count} daily reminders',19,TEAL,'bold')
    s.text(813,450,'Deadline  ·  Oct 13',18,'#486655','book','rt')
    return im


NOTES=grain(W,H,'#efdfbd',4032,1.6)


def columns(t,b):
    im=NOTES.copy();s=Surface(im)
    s.rect(0,0,W,39,'#d8bd8d');s.track(28,13,'HARRY’S MEETING MINUTES',13,NAVY,tracking=1.4)
    s.text(32,81,'Where the process broke down',45,NAVY,'serif');s.line([(34,158),(817,158)],'#bba884',1.25)
    for x,label,n in [(35,'VENDOR EMAILS','3'),(440,'CALENDAR ALERTS','21')]:
        s.rect(x,186,377,194,'#f8edcf','#c6b58c',1.2,4)
        s.label(x+18,207,label,'#695a47',15);s.text(x+18,250,n,56,TEAL,'narrow');s.text(x+18,331,'Sent before Oct 13',18,'#57655c','book')
    if t>=b['start']+1.66:
        q=ease((t-b['start']-1.66)/.50);s.line([(35,412),(35+782*q,412)],RUST,2)
        s.text(35,445,'Same deadline',23,RUST,'italic')
    return im


def invoice(t,b,with_email):
    im=support_bg().copy();s=Surface(im)
    if b['key']=='yesterday':
        chat_header(s,'Brain',217,RUST)
        s.rect(78,251,716,80,'#f3e2d7','#dcc1b2',1,6);s.text(95,278,'Can the renewal start yesterday?',23,NAVY,'book');return im
    chat_header(s,'Support',215,TEAL)
    s.text(78,256,'We can renew it today.',24,NAVY,'book')
    if with_email:
        s.rect(77,308,722,133,'#edece3','#c9c5b3',1,6)
        envelope(s,95,330,42,27)
        s.text(153,331,'Annual license renewal invoice',23,NAVY,'bold');s.text(154,372,'Attached to the Oct 12 email',18,'#556c70')
        s.rect(568,371,211,47,BLUE,r=5);s.text(673,386,'Open renewal email',18,CREAM,'bold','mt')
        if b['key']=='click':
            p=ease((t-b['start']-.22)/.85);cursor(s,455+215*p,421-24*p,.85)
    return im


@lru_cache(maxsize=1)
def split_bg():
    im=Image.new('RGB',(px(W),px(H)),'#c2c8c5');s=Surface(im)
    for i,(left,title,top_color) in enumerate([(0,'BRAIN’S SCREEN','#315f76'),(433,'PINKY’S VIEW','#4e725f')]):
        c=s.at(left,0);c.rect(0,0,419,H,'#faf3e6');c.rect(0,0,419,41,top_color)
        c.track(19,15,title,13,CREAM,tracking=1.4)
        c.label(19,73,'SUPPORT ATTACHMENT','#59737a',12);c.line([(18,102),(402,102)],'#d0c7b6')
        envelope(c,23,143,85,54)
        c.text(22,234,'Renewal invoice',33,NAVY,'serif');c.text(24,297,'October 12 email',19,'#536d75','book')
        tint=BLUE if i==0 else '#e5e7e1';text_color=CREAM if i==0 else '#87928d';border=None if i==0 else '#bac6bb'
        c.rect(23,354,370,56,tint,border,1,5)
        if i==1:padlock(c,46,375,'#8c9990')
        c.text(208,372,'Open renewal email',20,text_color,'bold','mt')
        status='Presenter can open this' if i==0 else 'View only'
        c.label(24,438,status.upper(),'#5e756c',13)
    return im


def screenshare(b,t,click):
    im=split_bg().copy();s=Surface(im)
    prog=ease((t-click+1.01)/.86);x=604+79*prog;y=425-43*prog
    cursor(s,x,y,.91);ring(s,x,y,t-click,'#c67654')
    if 0<t-click<1.92:
        c=s.at(639,317);c.rect(2,3,133,33,'#ded4c5',r=4);c.rect(0,0,133,33,NAVY,r=4);c.text(66,9,'View only',16,CREAM,'bold','mt')
    return im


@lru_cache(maxsize=1)
def forwarded():
    im=Image.new('RGB',(px(W),px(H)),'#f9eedb');s=Surface(im)
    window(s,'Kumar is presenting','Mail')
    s.track(34,66,'INBOX',14,TEAL,tracking=1.7);s.text(30,103,'Fwd: Annual license renewal',41,NAVY,'serif');s.line([(32,166),(816,166)],RULE)
    s.text(33,191,'From: Kumar',18,'#425a6f','bold');s.text(33,222,'To: Brain',18,'#425a6f','bold')
    s.rect(33,281,786,159,'#efe5d0','#cab899',1.2,5)
    s.label(56,307,'ORIGINAL MESSAGE','#755b4b',13);s.text(56,350,'To Brain  ·  Oct 12',21,NAVY,'book');s.text(56,394,'Attachment: Renewal invoice',17,TEAL,'bold')
    return im


def new_reminder(t,b):
    im=grid_base().copy();s=Surface(im)
    s.rect(0,39,W,H-39,'#e4eadc');s.rect(94,83,683,371,'#bbcab9',r=6);s.rect(87,76,683,371,'#fff8e8','#9cad9f',1.35,6)
    s.rect(88,77,681,50,'#b6cfbe',r=5);bell(s,107,87,TEAL,1.08);s.label(151,97,'NEW CALENDAR REMINDER',TEAL,14)
    s.text(111,163,'Renew payments license',36,NAVY,'serif');s.text(113,226,'Today  ·  9:15 AM',20,'#4c685c','book')
    s.line([(111,275),(740,275)],RULE);s.text(113,311,'Invitee: Brain',20,NAVY,'bold')
    if t-b['start']>1.13:
        s.ell(663,335,53,53,'#d5e9d5',TEAL,1.4);check(s,677,350,25,TEAL,3.4)
    s.text(113,396,'Reminder saved' if t-b['start']>1.13 else 'Saving reminder…',17,TEAL,'bold')
    return im
