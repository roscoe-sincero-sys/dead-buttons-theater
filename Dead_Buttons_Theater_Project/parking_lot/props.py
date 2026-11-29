"""The same test phone on two networks and the fictional test plan."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,chip,bars,lot,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#566a81'
PANEL='#faf2e4'
MUTED='#646d78'
URL='payments.example.test'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,9,19,13,None,CREAM,1.4,2);s.line([(17,25),(27,25)],CREAM,1.3)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#e2eaf0','sans','rt')
    return im


def heading(s,title,sub):
    s.text(28,75,title,42,INK,'serif');s.text(31,135,sub,18,MUTED,'book');edge(s,31,170,790)


def wifi(s,x,y,ink):
    for r,dy in ((15,0),(11,5),(7,10)):s.arc(x+15-r,y+dy,r*2,15,204,336,ink,1.8)
    s.ell(x+13,y+19,4,4,ink)


def triangle(s,x,y,size):
    s.poly([(x+size/2,y),(x+size,y+size*.84),(x,y+size*.84)],'#c98663',RUST,1.1)
    s.text(x+size/2,y+size*.29,'!',max(9,size*.37),CREAM,'bold','mt')


def ring(s,x,y,age,ink=TEAL):
    if 0<=age<.36:
        r=5+53*age;s.ell(x-r,y-r,r*2,r*2,None,ink,2.3 if age<.2 else 1.1)


def phone_body(s,office,loading):
    a=s.at(80,65)
    a.rect(7,10,236,380,'#b6a8a2',r=21);a.rect(0,0,236,380,'#414459',INK,1.9,20)
    a.rect(9,9,218,362,'#f7ecd6',r=14);a.rect(82,9,73,14,'#414459',r=6)
    a.text(20,23,'10:21',10,MUTED,'bold')
    wifi(a,189,15,RUST) if office else bars(a,192,16,TEAL)
    a.rect(13,47,209,30,'#e5e4df',r=3);a.text(23,56,URL,11,MUTED,'mono')
    if loading:
        a.text(26,129,'Refreshing…',21,INK,'serif')
    elif office:
        triangle(a,27,101,38)
        a.text(23,147,'Your connection',24,INK,'serif');a.text(23,179,'is not private',24,INK,'serif')
        a.text(23,237,'Certificate authority',14,MUTED,'book');a.text(23,261,'is not trusted',14,MUTED,'book')
    else:
        a.track(23,102,'PAYMENTS',12,TEAL,tracking=1.15);edge(a,23,133,185)
        a.text(22,151,'Payment portal',25,INK,'serif');a.text(25,198,'Test invoice',17,MUTED,'book')
        a.text(23,227,'$1.00 due',24,TEAL,'serif')
        a.rect(24,286,182,44,BLUE,r=4);a.text(115,299,'Pay Now',17,CREAM,'bold','mt')
    a.rect(87,351,61,4,'#837b80',r=2)


def mobile(t,b,events):
    office=events['office']<=t<events['mobile']
    loading=events['refresh']<=t<events['refresh']+.34
    im=shell('Pinky','Same phone · Same address','#eae1db');s=Surface(im);phone_body(s,office,loading)
    s.text(363,77,'Pinky’s test phone',40,INK,'serif');s.text(366,134,URL,16,MUTED,'mono');edge(s,366,169,454)
    s.rect(365,199,456,210,'#f4e6d3' if office else '#e6eddd','#c3bba8',1.15,6)
    s.label(386,220,'NETWORK',RUST if office else TEAL,12)
    s.text(386,246,'Office Wi-Fi' if office else 'Mobile data',29,INK,'serif')
    if office:wifi(s,753,231,RUST)
    else:bars(s,753,231,TEAL)
    edge(s,386,292,408)
    if loading:s.text(386,314,'Refreshing…',22,INK,'serif')
    elif office:
        s.text(386,315,'Your connection is not private',24,RUST,'serif');s.text(387,362,'NET::ERR_CERT_AUTHORITY_INVALID',14,MUTED,'mono')
    else:
        s.text(386,313,'Payments page opens',26,TEAL,'serif');s.text(387,365,'Location: Pinky’s desk',16,MUTED,'book')
    if b['key'] in ('office','refresh','switch'):
        at=events['mobile'] if b['key']=='switch' else events[b['key']]
        q=ease((t-at+.76)/.65);x,y=694+71*q,298-51*q;cursor(s,x,y,.88);ring(s,x,y,t-at)
    return im


SHEET=grain(W,H,'#efdfbc',19503,1.69)


def chart(title,kicker):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#dcbe8d');s.track(27,14,kicker,13,INK,tracking=1.5)
    s.text(29,77,title,42,INK,'serif');edge(s,31,152,788)
    return im,s


def certificates(t,b):
    im,s=chart('What the phone sees','KUMAR’S CERTIFICATE CHECK')
    for i,(label,issuer,result,col,bg) in enumerate([('MOBILE DATA','Example Public CA','Trusted',TEAL,'#e4ebd8'),('OFFICE WI-FI','Example Office CA','Not trusted',RUST,'#f2e5d3')]):
        x=31+i*403;s.rect(x,190,387,218,bg,'#c7bba4',1.15,5)
        s.label(x+18,211,label,col,12);edge(s,x+18,251,345)
        s.text(x+18,264,'Certificate issued by',17,MUTED,'book');s.text(x+18,297,issuer,24,INK,'serif')
        s.text(x+18,365,result+' on this phone',18,col,'bold')
    s.text(32,445,'Same address: '+URL,16,MUTED,'mono')
    return im


def results(t,b):
    im,s=chart('Same phone. Same address.','HARRY’S NETWORK TEST NOTES')
    for i,(label,result,col,bg) in enumerate([('Mobile data','Payments page opens',TEAL,'#e4ebd7'),('Office Wi-Fi','Privacy warning',RUST,'#f1e4d1')]):
        y=190+101*i;s.rect(31,y,790,83,bg,'#c9bca7',1.12,5)
        s.text(52,y+23,label,25,INK,'serif');s.text(796,y+27,result,18,col,'bold','rt')
    s.text(33,422,'Tested at Pinky’s desk',18,MUTED,'book')
    return im


def exterior(t,b):
    im,s=chart('Proposed test location','HARRY’S NETWORK TEST NOTES')
    p=ease((t-b['start']-.39)/.62);lot(s,33,176,.89,p)
    s.rect(526,221,294,169,'#f8edcf','#c3ab85',1.15,5)
    s.label(545,244,'LOCATION',RUST,12);s.text(544,276,'Parking lot',30,INK,'serif');edge(s,546,327,253)
    s.text(546,346,'Use mobile data',19,TEAL,'bold')
    return im


def list_panel(t,b):
    im,s=chart('Supported environments','HARRY’S TEST PLAN')
    for i,label in enumerate(('Production','Staging','Parking lot')):
        y=181+i*85
        if i==2 and b['key']=='list':
            q=ease((t-b['start']-1.30)/.78);label=label[:round(len(label)*q)]
        s.rect(32,y,788,71,'#edf0db' if i==2 else '#fbefd1','#c5b697',1.1,5)
        s.label(50,y+26,str(i+1).zfill(2),RUST if i==2 else MUTED,13)
        s.text(99,y+17,label,29,TEAL if i==2 else INK,'serif')
        if i==2 and label=='Parking lot':s.text(795,y+24,'Mobile data',18,TEAL,'bold','rt')
    return im
