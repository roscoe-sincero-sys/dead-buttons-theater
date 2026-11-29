"""Survey, hold screen and response report used in the fictional call."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,pill,receiver,waves,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#4d657a'
PANEL='#faf2e4'
MUTED='#606c75'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,20,13,None,CREAM,1.45,2);s.line([(17,25),(26,25)],CREAM,1.25)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#e0e8ee','sans','rt')
    return im


def heading(s,title,sub):
    s.text(27,74,title,40,INK,'serif');s.text(30,134,sub,18,MUTED,'book');edge(s,31,169,790)


def ring(s,x,y,age,color=TEAL):
    if 0<=age<.34:
        r=5+52*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.35 if age<.18 else 1.1)


@lru_cache(maxsize=1)
def survey_bg():
    im=shell('Kumar','Payments call');s=Surface(im)
    heading(s,'Payments line survey','Customer test call')
    s.rect(31,197,790,234,'#f1ebdf','#c4bdb3',1.15,6)
    s.ell(52,218,50,50,'#d9e7d9');receiver(s,62,221,.74,TEAL)
    s.text(125,226,'Did we solve your problem?',33,INK,'serif');edge(s,54,297,742)
    return im


def survey(t,b,events):
    im=survey_bg().copy();s=Surface(im);key=b['key']
    attempt=events['yes'] if key=='yes' else events['no'] if key=='no' else -100
    chosen=(1 if key=='yes' else 2) if 0<=t-attempt<.38 else 0
    for i,label in enumerate(('Yes','No')):
        x=55+i*376;wiggle=1 if i+1==chosen else 0
        s.rect(x,325,365,66,'#738da1' if wiggle else '#dce8e2','#7394a0',1.2,6)
        s.ell(x+16,341,34,34,BLUE);s.text(x+33,349,str(i+1),16,CREAM,'bold','mt')
        s.text(x+74,347,label,24,INK,'bold')
    if key in ('yes','no'):
        end=240 if key=='yes' else 616;p=ease((t-attempt+.6)/.50)
        x=416+(end-416)*p;y=417-55*p;cursor(s,x,y,.92);ring(s,x,y,t-attempt)
    return im


@lru_cache(maxsize=2)
def hold_bg(last):
    im=shell('Kumar','Support queue');s=Surface(im)
    heading(s,'Payments support','Customer test call · '+('Call back' if last else 'Returned from survey'))
    s.rect(30,197,790,202,'#e6ece1','#becbbd',1.2,6)
    s.ell(52,221,75,75,'#d4e4d3');receiver(s,68,235,.94,TEAL)
    s.text(153,229,'Please stay on the line',38,TEAL,'serif')
    s.text(155,295,'Waiting for a payments representative.',20,INK,'book')
    edge(s,31,431,790);s.text(35,450,'No new response recorded' if last else 'Selected: No    ·    Response not recorded',16,MUTED,'mono')
    return im


def holding(t,b,events):
    last=b['key']=='tag';im=hold_bg(last).copy();s=Surface(im)
    start=events['call_back'] if last else events['hold'];q=max(0,t-start)
    waves(s,620,300,q,'#679487',11)
    s.text(154,349,'ON HOLD',13,TEAL,'monob')
    return im


@lru_cache(maxsize=1)
def response_bg():
    im=shell('Kumar','Survey confirmation');s=Surface(im)
    heading(s,'Payments line survey','Customer test call · Second attempt')
    s.rect(31,199,790,178,'#e6edde','#b8c7b5',1.2,6)
    s.ell(53,220,62,62,'#d3e6d0',TEAL,1.15);check(s,69,238,29,TEAL,3.4)
    s.text(139,232,'Response recorded',36,TEAL,'serif')
    s.text(140,303,'Did we solve your problem?  Yes.',20,INK,'book')
    return im


def response(t,b,events):
    im=response_bg().copy();s=Surface(im)
    ended=t>=events['hangup']
    if ended:
        s.text(33,416,'Call ended',19,RUST,'bold')
        if b['key'] in ('change','callback'):
            s.rect(578,400,242,45,'#e7e2d9','#c5bdae',1.1,5);padlock(s,596,415,'#998b7d')
            s.text(705,414,'Change answer',17,'#908475','bold','mt')
        else:s.text(819,419,'No payment was taken',17,MUTED,'book','rt')
    else:s.text(33,419,'Closing the call…',18,MUTED,'book')
    return im


@lru_cache(maxsize=1)
def redial_bg():
    im=shell('Kumar','Customer test call');s=Surface(im)
    heading(s,'Calling the payments line','Customer test call · Retry')
    s.rect(31,199,790,176,'#e7eadd','#bec6b6',1.15,6);receiver(s,60,238,1.09,TEAL)
    s.text(138,239,'Dialing again…',39,TEAL,'serif')
    return im


def redial(t,b,events):
    im=redial_bg().copy();s=Surface(im);q=max(0,t-events['redial'])
    waves(s,634,282,q,'#6b9185',13)
    return im


PAPER_SHEET=grain(W,H,'#efdfbc',11762,1.65)


def report(t,b):
    im=PAPER_SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dec093');s.track(27,14,'PAYMENTS LINE SURVEY REPORT',13,INK,tracking=1.5)
    s.text(29,77,'Did we solve your problem?',42,INK,'serif');edge(s,30,150,788)
    s.rect(32,190,338,250,'#e4ebd8','#adbfa7',1.2,5)
    s.text(52,226,'100% Yes',43,TEAL,'serif');s.text(54,302,'1 response recorded',20,INK,'book')
    edge(s,53,367,290);s.text(53,396,'Based on saved answers',16,MUTED,'book')
    s.rect(392,190,427,250,'#f9efd4','#c7b593',1.15,5)
    for i,(label,value,color) in enumerate([('Recorded Yes','1',TEAL),('Recorded No','0',RUST)]):
        x=420;y=232+i*83
        s.text(x,y,label,23,INK,'book');s.text(795,y-4,value,29,color,'serif','rt')
        edge(s,x,y+47,375)
    if b['key']=='twice':s.text(420,405,'Two button presses heard on the call.',17,RUST,'book')
    elif b['key']=='counts':s.text(420,405,'Only one made it into the report.',17,TEAL,'book')
    return im
