"""The customer checkout, tests and release note visible on the call."""
from functools import lru_cache
from PIL import Image
from art import (Surface,px,ease,grain,cursor,padlock,edge,check,cross,pill,
                 INK,DARK,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,BLUE,RULE)

W,H=852,497
NAV='#4d675c'
PANEL='#faf4e7'
SOFT='#5e6e66'


def shell(who,context,fill=PANEL):
    im=Image.new('RGB',(px(W),px(H)),fill);s=Surface(im)
    s.rect(0,0,W,35,NAV);s.rect(13,10,19,12,None,CREAM,1.45,2);s.line([(17,25),(27,25)],CREAM,1.35)
    s.text(43,10,f'{who} is presenting',15,CREAM,'bold');s.text(W-16,10,context,13,'#e0e9d9','sans','rt')
    return im


def heading(s,title,detail):
    s.text(28,76,title,41,INK,'serif');s.text(31,137,detail,18,SOFT,'book');edge(s,31,172,790,'#d1c8b2')


def ring(s,x,y,age,color=RUST):
    if 0<=age<.39:
        r=6+54*age;s.ell(x-r,y-r,2*r,2*r,None,color,2.3 if age<.20 else 1.1)


def spin(s,x,y,t):
    s.ell(x-10,y-10,20,20,None,'#9eb3a5',1.25);a=(t*286)%360
    s.arc(x-10,y-10,20,20,a,a+110,TEAL,2.3)


@lru_cache(maxsize=1)
def initial_report():
    im=shell('Brain','Test summary');s=Surface(im)
    heading(s,'Payments app test run','Duplicate-payment fix')
    s.rect(30,208,791,213,'#e7eddb','#bbc9ae',1.2,6)
    s.ell(56,240,74,74,'#d0e1c8',TEAL,1.25);check(s,74,259,36,TEAL,3.8)
    s.text(157,240,'All tests passed',41,TEAL,'serif');s.text(158,307,'1 passed  ·  0 failed',24,INK,'book')
    edge(s,56,364,738,'#bcccb6');s.text(56,386,'Latest automated test run',16,'#5c7462','mono')
    return im


SHEET=grain(W,H,'#efdfbb',681,1.65)


def schedule(t,b):
    im=SHEET.copy();s=Surface(im)
    s.rect(0,0,W,41,'#d8ba89');s.track(28,14,'HARRY’S TEST NOTES',14,INK,tracking=1.5)
    s.text(31,74,'When did we test the customer flow?',38,INK,'serif');edge(s,31,145,791)
    s.line([(100,278),(745,278)],'#8d997c',2.6)
    for x,time,title,sub,color in [(140,'9:02','Customer flow tested','Earlier build',TEAL),(481,'9:11','Pay Now changed','New build',RUST)]:
        s.ell(x-7,270,14,14,color);s.label(x-19,221,time,color,15)
        s.text(x-48,314,title,26,INK,'serif');s.text(x-47,356,sub,16,SOFT,'book')
    if b['key']=='before':
        p=ease((t-b['start']-.5)/.55);s.line([(92,406),(92+619*p,406)],RUST,2)
        s.text(93,423,'The customer test happened before the button change.',19,RUST,'italic')
    return im


@lru_cache(maxsize=1)
def invoice():
    im=shell('Pinky','Customer test account');s=Surface(im)
    s.rect(0,35,W,34,'#e4e7dc');padlock(s,75,45,'#718077');s.text(96,46,'payments.example.test / invoice',13,'#596e64')
    for i,c in enumerate(('#8a9d91','#aab6a7','#c3cab9')):s.ell(15+i*13,48,7,7,c)
    edge(s,0,68,W,'#c6cdbf')
    s.text(28,96,'Pay this invoice',41,INK,'serif');s.text(31,157,'Customer account · Test mode',18,SOFT,'book');edge(s,31,192,790)
    s.rect(30,222,386,206,'#f5ead4','#d0bb9c',1.2,6);s.label(51,245,'INVOICE TEST-1042','#745f48',13)
    s.text(50,290,'$1.00',56,INK,'serif');s.text(51,383,'No real charge',16,SOFT)
    s.rect(443,222,378,206,'#ebede4','#c6c9ba',1.2,6);s.text(465,246,'Payment',29,INK,'serif');s.text(466,293,'Amount due  ·  $1.00',18,SOFT)
    s.rect(465,335,332,48,'#e2e3dc','#c4c7bb',1,5);padlock(s,484,350,'#8d988d');s.text(632,349,'Pay Now',20,'#818b81','bold','mt')
    s.text(467,401,'No payment submitted',15,'#66766b','book')
    return im


def checkout(t,b,events):
    im=invoice().copy();s=Surface(im)
    at=events['failed_click'] if b['key']=='still_grey' else events['early_click']
    p=ease((t-at+1.02)/.85);x,y=537+98*p,424-64*p
    if b['key']!='customer':cursor(s,x,y,.92);ring(s,x,y,t-at)
    return im


@lru_cache(maxsize=1)
def test_bg():
    im=shell('Harry','Duplicate-payment test');s=Surface(im)
    heading(s,'Duplicate-payment check','Automated test · Run against the new build')
    s.rect(29,203,792,207,'#f7edda','#d0bea3',1.2,6)
    s.label(53,226,'TEST STEPS','#736351',13);s.text(52,256,'Attempt to click Pay Now twice.',26,INK,'book')
    edge(s,52,318,743);s.label(53,339,'PASSING CONDITION','#736351',13);s.text(51,367,'Fewer than 2 payments.',24,INK,'book')
    return im


def first_test(t,b,events):
    im=test_bg().copy();s=Surface(im)
    for i,shot in enumerate(('first_attempt','second_attempt')):
        if t<events[shot]:continue
        x=667+i*55;s.ell(x,239,35,35,'#dbdfcf','#879e8c',1.15)
        s.text(x+18,246,str(i+1),17,TEAL,'bold','mt')
        ring(s,x+17,y=256,age=t-events[shot],color='#c7885e')
    if t>=events['pass']:
        s.rect(29,423,792,49,'#e4ecdc','#afc2ac',1.0,5);check(s,47,439,17,TEAL,2.3)
        s.text(76,437,'PASS',19,TEAL,'bold');s.text(800,434,'0 payments',23,INK,'serif','rt')
    return im


@lru_cache(maxsize=1)
def compare_bg():
    im=shell('Kumar','Test results');s=Surface(im)
    heading(s,'Payment test results','Duplicate prevention and the customer payment check')
    for i,(name,rule_text,sub) in enumerate([('Duplicate prevention','Fewer than two','Expected payments'),('Customer payment','Exactly one','Expected payments')]):
        x=29+i*406;s.rect(x,195,386,222,('#e9eddd','#f2eadb')[i],'#c7c6b7',1.1,6)
        s.text(x+19,216,name,26,INK,'serif');s.label(x+20,270,sub.upper(),SOFT,11);s.text(x+20,295,rule_text,20,INK,'book')
        edge(s,x+19,344,344,'#c8ccba')
    return im


def compare(t,b,events):
    im=compare_bg().copy();s=Surface(im)
    check(s,48,369,19,TEAL,2.5);s.text(77,368,'PASS  ·  0 recorded',18,TEAL,'bold')
    if t>=events['fail']:
        cross(s,455,370,15,RUST,2.6);s.text(484,368,'FAIL  ·  0 recorded',18,RUST,'bold')
        s.text(31,444,'One test passed. One test failed.',18,INK,'book')
    elif t>=events['run']:
        spin(s,463,378,t);s.text(484,370,'Running…',17,TEAL,'bold')
    elif b['key']=='run':
        s.rect(465,358,316,41,BLUE,r=4);s.text(622,370,'Run customer payment test',17,CREAM,'bold','mt')
        p=ease((t-events['run']+.96)/.84);x,y=532+105*p,444-69*p;cursor(s,x,y,.88);ring(s,x,y,t-events['run'],TEAL)
    else:
        s.text(457,369,'Test missing',17,SOFT,'mono')
    return im


def arithmetic(t,b):
    im=SHEET.copy();s=Surface(im);s.rect(0,0,W,41,'#d9bb8a');s.track(29,14,'KUMAR’S CHECK OF THE RESULT',13,INK,tracking=1.32)
    s.text(34,79,'Why the first test passed',43,INK,'serif');edge(s,34,154,779)
    s.rect(34,188,781,121,'#e8ecda','#b9c5a8',1.2,5);s.text(57,225,'0 < 2',43,TEAL,'narrow');s.text(251,236,'Zero is fewer than two.',25,INK,'book');check(s,752,228,28,TEAL,3)
    if b['key']=='one':
        q=ease((t-b['start']-.23)/.53);s.rect(34,330+13*(1-q),781,114,'#f6e5ce','#d3b99b',1.2,5)
        s.text(57,358+13*(1-q),'0 < 1',43,RUST,'narrow');s.text(251,370+13*(1-q),'Zero is also fewer than one.',25,INK,'book')
    return im


def notes(t,b):
    im=SHEET.copy();s=Surface(im);s.rect(0,0,W,41,'#d8ba8a');s.track(29,14,'PAYMENTS APP RELEASE NOTES',14,INK,tracking=1.35)
    s.text(33,72,'Duplicate-payment update',44,INK,'serif');edge(s,33,148,782)
    s.rect(33,183,782,244,'#fcf0d2','#c9b596',1.15,5)
    s.label(56,205,'FIXED',TEAL,14);s.text(56,236,'Duplicate payments',26,INK,'book');edge(s,55,285,737)
    s.label(56,315,'LIMITATIONS' if b['key'] in ('limitations','plural','payments') else 'KNOWN ISSUE',RUST,14)
    if b['key']=='payments':
        q=ease((t-b['captions'][1][0])/.46);v='Payments.';line=v[:round(len(v)*q)]
    elif b['key']=='plural':line=''
    else:line='Cannot make a payment.' if b['key']!='limitations' else 'Cannot make a payment.'
    s.text(55,353,line,30,RUST,'italic');s.label(56,451,'DRAFT','#74665b',13)
    return im
