"""Status graph, calendar form, and disabled clock controls for the episode."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,clock,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#6a6254'
PANEL='#fbf2e3'
MUTED='#71665b'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.4,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#e9dfcd','sans','rt')
    return im


def heading(s,title,note):
    s.text(28,74,title,41,INK,'serif');s.text(31,134,note,18,MUTED,'book');edge(s,31,169,789)


def ring(s,x,y,age,color=RUST):
    if 0<=age<.37:
        r=6+54*age;s.ell(x-r,y-r,r*2,r*2,None,color,2.4 if age<.21 else 1.1)


@lru_cache(maxsize=1)
def up_card():
    im=shell('Brain','Live status');s=Surface(im)
    heading(s,'Payments system status','Customer portal · Live view')
    s.rect(31,207,789,212,'#e7eddd','#bdc9af',1.15,6)
    s.ell(53,230,66,66,'#d3e3ca',TEAL,1.2);check(s,69,247,34,TEAL,3.4)
    s.text(141,237,'Service restored',39,TEAL,'serif');s.text(142,303,'10:00 AM',25,INK,'book');edge(s,54,350,743)
    s.text(54,373,'Payments and status page responding.',18,'#566a5d','book')
    return im


@lru_cache(maxsize=1)
def dashboard():
    im=shell('Brain','Uptime dashboard');s=Surface(im)
    heading(s,'Payments uptime','Live report · Current time 10:06 AM')
    s.rect(31,207,787,215,'#e7eddd','#b5c6af',1.15,6)
    s.label(53,230,'UPTIME SINCE LAST RESTORE',TEAL,13)
    s.text(50,265,'6 minutes',57,TEAL,'serif');clock(s,716,298,61,10,6,0)
    s.text(53,366,'Started at 10:00 AM',20,INK,'book')
    return im


SHEET=grain(W,H,'#efdfbb',31057,1.67)


def timeline(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#ddbe8d');s.track(28,14,'KUMAR’S INCIDENT TIMELINE',13,INK,tracking=1.47)
    s.text(29,79,'The hour before recovery',42,INK,'serif');edge(s,31,150,789)
    x0,finish=54,793;res=x0+(finish-x0)*60/66
    s.label(55,193,'9:00 AM',RUST,14);s.text(res-9,192,'10:00 AM',16,TEAL,'mono','rt')
    s.rect(x0,229,res-x0,40,'#bc7866',r=3)
    s.rect(res,229,finish-res,40,'#6c9f83',r=3)
    for x in (x0,res,finish):s.line([(x,223),(x,276)],INK,1.4)
    s.text(63,242,'Payments unavailable',17,'#fff3db','bold')
    s.text(802,285,'10:06 AM',16,TEAL,'mono','rt')
    for i,(label,value,c,bg) in enumerate([('DOWNTIME','60 minutes',RUST,'#f4e3cf'),('UPTIME SINCE RESTORE','6 minutes',TEAL,'#e5ebd5')]):
        x=31+403*i;s.rect(x,333,387,109,bg,'#c8b698',1.04,5)
        s.label(x+19,352,label,c,12);s.text(x+18,380,value,30,INK,'serif')
    return im


@lru_cache(maxsize=1)
def plan_bg():
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#d8bb89');s.track(28,14,'HARRY’S INCIDENT NOTES',13,INK,tracking=1.5)
    s.text(29,78,'Payments outage report',42,INK,'serif');edge(s,31,150,789)
    s.rect(32,190,787,211,'#fcf0d1','#cbb798',1.15,5)
    s.label(53,212,'WINDOW','#756251',13);s.text(53,248,'Today, 9:00–10:00 AM',29,INK,'book');edge(s,52,304,744)
    s.label(54,330,'CLASSIFICATION','#756251',13)
    return im


def plan(t,b):
    im=plan_bg().copy();s=Surface(im)
    text='Planned maintenance';p=ease((t-b['start']-1.25)/1.43) if b['key']=='planned' else 1
    s.text(53,359,text[:round(len(text)*p)],28,RUST,'italic')
    return im


@lru_cache(maxsize=2)
def calendar_bg(future):
    im=shell('Harry' if future else 'Pinky','Maintenance calendar');s=Surface(im)
    heading(s,'Schedule maintenance','Payments service · Calendar')
    s.rect(31,192,790,214,'#f5ecd8','#cbbca3',1.15,6)
    s.label(53,214,'EVENT',MUTED,12);s.text(53,242,'Planned maintenance',29,INK,'serif');edge(s,54,289,744)
    for i,(k,label) in enumerate([('DATE','Tomorrow' if future else 'Today'),('START','9:00 AM'),('END','10:00 AM')]):
        x=54+248*i;s.label(x,311,k,TEAL if future else MUTED,12)
        s.rect(x,336,216,39,'#fcf3dd','#c7b9a2',1.03,4);s.text(x+12,347,label,17,INK,'bold')
    if future:
        s.rect(633,427,186,43,BLUE,r=5);s.text(725,439,'Save',18,CREAM,'bold','mt')
    else:
        s.rect(633,427,186,43,'#e4e0d5','#c7bfae',1.05,5);padlock(s,649,440,'#998e7e');s.text(735,439,'Save',18,'#8f8373','bold','mt')
        s.text(31,439,'You can’t schedule a maintenance window in the past.',16,RUST,'book')
    return im


def calendar(t,b,events,future):
    im=calendar_bg(future).copy();s=Surface(im)
    if future:
        if t>=events['repeat']:
            chip(s,31,427,'REPEATS WEEKLY','#e2ead7',TEAL)
            s.rect(633,427,186,43,'#dce8d6','#b7c7ac',1.0,5);check(s,654,438,16,TEAL,2.15);s.text(729,439,'Saved',18,TEAL,'bold','mt')
            ring(s,715,449,t-events['repeat'],TEAL)
        else:s.text(30,439,'Does not repeat',17,MUTED,'book')
        if b['key']=='recurring' and t<events['repeat']:
            p=ease((t-events['repeat']+.85)/.72);cursor(s,588+127*p,472-24*p,.91)
    else:
        if b['key']=='time':
            p=ease((t-b['start']-.23)/.64);cursor(s,538-146*p,421-63*p,.88)
        elif b['key']=='save':
            at=events['save'];p=ease((t-at+1.03)/.91);x,y=612+119*p,399+47*p;cursor(s,x,y,.92);ring(s,x,y,t-at)
    return im


def clock_panel(t,b,events):
    im=shell('Pinky','Windows desktop','#e5ddd1');s=Surface(im)
    heading(s,'System clock','Pinky’s computer')
    s.rect(32,195,788,237,'#f7efe0','#c8bcae',1.2,6)
    clock(s,158,306,75,10,6,11+(t-b['start'])*5)
    s.label(276,218,'DATE AND TIME SETTINGS',TEAL,13);s.text(274,249,'Today, 10:06 AM',28,INK,'serif')
    for i,txt in enumerate(('Change date and time…','Change time zone…')):
        y=304+i*53;s.rect(275,y,511,44,'#e3e0d8','#c6bdb2',1.1,4);padlock(s,291,y+13,'#9a9084')
        s.text(320,y+13,txt,17,'#8b8278','bold')
    if b['key']=='grey':
        at=events['clock'];p=ease((t-at+1.05)/.88);x,y=521+145*p,387-60*p;cursor(s,x,y,.88);ring(s,x,y,t-at)
    return im
