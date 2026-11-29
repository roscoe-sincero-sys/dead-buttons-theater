"""Fictional browser, recovery slides and notebook used inside the call."""
from functools import lru_cache
import math
from PIL import Image
from art import Surface,px,ease,grain,cursor,padlock,check,chip, INK,DARK,PLUM,LILAC,PAPER,CREAM,RUST,SALMON,GOLD,TEAL,MINT,RULE

W,H=852,497
INNER=H-34


def shell(presenter):
    im=Image.new('RGB',(px(W),px(H)),'#d3cfce');s=Surface(im)
    s.rect(0,0,W,34,'#52465e')
    s.rect(12,9,19,12,None,'#f2ead9',1.4,2);s.line([(15,24),(27,24)],'#f2ead9',1.3)
    s.text(43,10,presenter+' is presenting',15,CREAM,'bold')
    s.text(W-16,10,'Shared window',13,'#e1d7e5','sans','rt')
    return im


def browser(s,w,address):
    s.rect(0,0,w,36,'#e1dfe3')
    for i,col in enumerate(['#b19caa','#beafb5','#c9bec4']):s.ell(15+i*12,14,6,6,col)
    padlock(s,72,11,'#6e6378');s.text(91,11,address,14,'#514a5e')
    s.line([(0,35),(w,35)],'#c5bfc6')


def app_brand(s,x,y):
    s.rect(x,y,28,28,PLUM,r=4)
    for i,h in enumerate([7,12,17]):s.rect(x+6+6*i,y+21-h,3,h,'#efd2a0')
    s.text(x+39,y+4,'Payments',21,INK,'bold')


@lru_cache(maxsize=1)
def start_desktop():
    im=shell('Pinky');a=Surface(im,0,34);a.rect(0,0,W,INNER,'#faf5ec');browser(a,W,'payments.example.test');app_brand(a,26,58)
    a.line([(27,105),(W-29,105)],'#d3c7c4');a.rect(30,151,420,175,'#f1dad2','#d4aca4',1,4);a.rect(30,151,5,175,RUST)
    a.text(51,178,'License expired',33,RUST,'serif');a.text(51,231,'Payments are unavailable.',19,'#754e48');a.text(51,278,'The account owner can renew.',16,'#664b4d')
    a.rect(10,425,830,29,'#564a60',r=3)
    for i in range(4):a.rect(24+i%2*6,432+i//2*6,5,5,'#e2dbea')
    a.text(47,433,'Windows',12,CREAM)
    return im


def ringing(s,x,y,age,color=RUST):
    if not 0<=age<.40:return
    r=6+age*50;s.ell(x-r,y-r,r*2,r*2,None,color,2.3 if age<.24 else 1.0)


def disabled(s,x,y,w,label):
    s.rect(x,y,w,38,'#e4e3e5','#c9c4ca',1.0,4)
    padlock(s,x+14,y+11,'#a09aa3');s.text(x+38,y+10,label,17,'#88848d','sans')


def date_window(t,b,event):
    im=start_desktop().copy();a=Surface(im,0,34);c=a.at(224,114)
    c.rect(5,6,593,288,'#a69ca8',r=7);c.rect(0,0,593,288,'#f8f6f4','#9d929c',1.5,6)
    c.rect(2,2,589,34,'#f0edf0',r=4);c.text(15,11,'Date and Time',18,INK,'bold');c.text(573,9,'×',19,'#62586a','sans','mt')
    c.text(19,57,'Date and Time',14,INK,'bold');c.text(144,57,'Additional Clocks',14,'#6c6572');c.line([(17,75),(576,75)],'#d4cdd5')
    cx,cy,r=81,145,38;c.ell(cx-r,cy-r,2*r,2*r,'#fffdf7','#8a8295',1.8)
    for i in range(12):
        q=math.pi*i/6;c.line([(cx+29*math.sin(q),cy-29*math.cos(q)),(cx+34*math.sin(q),cy-34*math.cos(q))],'#716478',1.3)
    for z,length,col,w in [(-.9,20,PLUM,3.2),(.25,27,PLUM,2.4),(t*.105,29,RUST,1.3)]:
        c.line([(cx,cy),(cx+length*math.sin(z),cy-length*math.cos(z))],col,w)
    c.ell(cx-2,cy-2,4,4,PLUM);c.text(150,99,'Thursday, October 15',19,INK,'bold');c.text(150,126,'10:15 AM',23,'#52475d')
    disabled(c,150,159,410,'Change date and time…');disabled(c,150,218,410,'Change time zone…')
    c.text(17,273,'Administrator permission required',12,'#756a78')
    q=ease((t-b['start']-1.4)/1.25);x=466+109*q;y=287+62*q
    ringing(a,x,y,t-event);cursor(a,x,y,.86)
    return im


def tone(index):return ['#302539','#264840','#514157'][index-1]


def slide(s,n,w,h):
    """Scale the same slide for slideshow, screen capture and editor thumbnails."""
    sc=w/852;c=s.at(0,0,sc);total=h/sc
    c.rect(0,0,852,total,tone(n))
    c.poly([(700,0),(852,0),(852,total),(570,total)],['#44334b','#2e584a','#66536a'][n-1])
    c.poly([(719,0),(730,0),(601,total),(590,total)],['#573e50','#436e56','#796278'][n-1])
    c.track(40,35,'PAYMENTS / PRODUCTION',13,'#e4c791',tracking=1.5)
    c.line([(40,66),(804,66)],['#7a6170','#668674','#927a86'][n-1],1)
    if n==1:
        c.text(38,105,'Recovery',64,CREAM,'book');c.text(35,184,'Console',72,'#f1c591','italic')
        c.text(42,271,'Restore access to the payments app.',20,'#ebdaea')
        c.rect(47,345,348,69,'#172c30',r=6);c.rect(42,340,348,69,'#5ca778','#88c49a',1,6)
        c.text(68,362,'Roll back clock',25,'#132c25','bold');c.text(365,360,'›',28,'#125139','bold','rt')
        c.ell(590,142,177,177,'#f6d6a1','#c19a75',2.1)
        for i in range(12):
            q=i*math.pi/6
            c.line([(678+65*math.sin(q),230+65*math.cos(q)),(678+73*math.sin(q),230+73*math.cos(q))],INK,2.2)
        c.line([(650,199),(677,230),(716,218)],INK,5)
        c.arc(574,126,208,208,141,316,'#e9b780',3.2);c.poly([(763,160),(784,159),(778,178)],'#e9b780')
    elif n==2:
        c.text(38,117,'Service',65,CREAM,'book');c.text(35,199,'restored.',77,'#dce7b2','italic');c.text(42,311,'Payments are back online.',23,'#e5efce')
        c.ell(527,119,209,209,'#3f6d57','#a9c289',2);c.ell(546,138,171,171,None,'#87b582',1.7);check(c,572,182,100,'#e7e9ac',11)
        c.rect(43,381,263,4,'#91b17a')
    else:
        c.text(38,133,'Questions?',79,CREAM,'italic');c.text(44,267,'Recovery plan',30,'#e6cfa2','book');c.line([(45,321),(392,321)],'#aa8794',1.4)
        c.ell(592,130,169,169,None,'#d1a986',2.4);c.text(676,160,'?',108,'#e7bb91','book','mt')


@lru_cache(maxsize=3)
def plate(n):
    im=shell('Brain');slide(Surface(im,0,34),n,W,INNER)
    return im


def slideshow(t,n,event,phase=''):
    im=plate(n).copy();s=Surface(im,0,34)
    if n==1:
        p=ease((t-event+1.35)/1.18);x,y=477-237*p,268+106*p
        ringing(s,x,y,t-event,'#c4e4b3')
        cursor(s,x,y,.9)
    elif n==2 and phase=='blank':
        p=ease((t-event+3.95)/1.7);x,y=470+27*p,366-246*p
        cursor(s,x,y,.9)
    elif n==2 and t-event<.55:
        ringing(s,240,374,t-event,'#c4e4b3')
    elif n==3:
        ringing(s,497,120,t-event,'#edc2a6');cursor(s,497,120,.9)
    return im


@lru_cache(maxsize=1)
def crashed_compare():
    im=Image.new('RGB',(px(W),px(H)),'#d4cad0');s=Surface(im)
    for x,name,color in [(0,'BRAIN’S SHARE','#31594a'),(431,'PINKY’S BROWSER','#624b62')]:
        s.rect(x,0,421,39,color);s.track(x+16,12,name,12,CREAM,tracking=1.1)
    c=s.at(0,39);c.rect(0,0,421,458,'#264840');c.line([(23,73),(394,73)],'#65866b')
    c.label(24,47,'PAYMENTS / PRODUCTION','#e7d5a3',11);c.text(22,128,'Service',49,CREAM,'book');c.text(20,190,'restored.',57,'#dce5b7','italic')
    c.ell(24,301,60,60,'#4d7b5b','#abc48e',1.3);check(c,37,318,33,'#e9e9b6',4.5)
    p=s.at(431,39);p.rect(0,0,421,458,'#faf5ec');browser(p,421,'payments.example.test');app_brand(p,22,61)
    p.line([(22,109),(398,109)],'#cdbebf');p.rect(17,139,386,197,'#f0ddd5','#d7b5ac',1,6);p.rect(17,139,5,197,RUST)
    p.text(38,166,'License expired',36,RUST,'serif');p.text(38,232,'Payments are unavailable.',19,'#734c49');p.text(38,283,'Contact the account owner.',16,'#785954');return im


def compare(t,event):
    im=crashed_compare().copy();a=Surface(im,431,39);age=t-event
    if -.65<age<.52:
        a.ell(373,10,22,22,'#c7bdca');a.arc(377,14,14,14,29+(max(0,age)*480)%360,292+(max(0,age)*480)%360,'#5d5066',1.5);cursor(a,384,24,.7)
    if .02<age<.19:
        a.rect(16,138,388,201,'#faf5ec',r=6)
    return im


@lru_cache(maxsize=1)
def draft():
    im=shell('Brain');s=Surface(im,0,34);s.rect(0,0,W,INNER,'#d8ced5');s.rect(0,0,W,37,'#f2eae8');s.text(16,11,'Recovery Console — slides',19,INK,'bold')
    s.text(832,13,'Editing view',14,'#776575','sans','rt');s.line([(0,36),(W,36)],'#ad9fab')
    s.rect(0,38,171,425,'#c5bac9');s.line([(170,38),(170,462)],'#a098a8')
    for i,key in enumerate([1,2,3]):
        y=64+i*112
        if key==3:s.rect(19,y-5,142,91,'#9e789a',r=3)
        s.label(5,y+9,str(key),INK,11);slide(s.at(24,y),key,131,81)
    slide(s.at(186,72),3,650,348)
    s.label(22,446,'SLIDE 3 OF 3',INK,11);return im


@lru_cache(maxsize=1)
def renewal_page():
    im=shell('Brain');s=Surface(im,0,34);s.rect(0,0,W,INNER,'#faf5ec');browser(s,W,'accounts.example.test / renew');app_brand(s,27,58)
    s.text(827,67,'Account portal',16,'#706779','sans','rt');s.line([(28,103),(823,103)],'#d4c7c4')
    s.text(27,139,'License renewal',45,INK,'serif');s.text(28,202,'Production web application',20,'#685c6f')
    s.rect(28,256,796,117,'#f0e7dd','#c8b9bb',1,5);s.text(49,282,'Sign in as the account owner.',23,INK,'bold');s.text(50,326,'Owner: Brain',17,'#725f6d');
    s.rect(591,291,194,51,'#405f83',r=5);s.text(687,307,'Sign in',21,'#fff7e8','bold','mt')
    disabled(s,588,400,197,'Renew license');s.label(46,418,'STATUS: LICENSE EXPIRED',RUST,13);return im


def renewal(t,events,b):
    im=renewal_page().copy();s=Surface(im,0,34)
    t_start=events['open_live'];t_grey=events['renew'];t_circle=events['circle']
    d=ease((t-t_start-.30)/1.7);x,y=525+175*d,225+190*d
    if b['key']=='sign_in':
        f=ease((t-b['start']-.27)/1.4);x=700-28*f;y=415-102*f
    elif b['key'] in ('for_me','circle','minutes'):x,y=672,313
    cursor(s,x,y,.95);ringing(s,700,415,t-t_grey)
    if t>=t_circle:
        frac=ease((t-t_circle)/.50)
        coords=[]
        for i in range(max(3,int(64*frac))):
            a=-.22+math.tau*i/60
            rr=1+.014*math.sin(a*8)+.028*math.cos(a*5)
            coords.append((687+111*math.cos(a)*rr,314+37*math.sin(a)*rr))
        s.line(coords,'#af513c',3.5)
        if frac>.94:
            s.line([(799,345),(822,388),(800,372)],'#af513c',3)
    return im


@lru_cache(maxsize=1)
def notebook_base():
    im=grain(W,H,'#f0e2bf',1451,1.8);s=Surface(im);s.rect(0,0,W,44,'#d6b78f');s.track(26,15,'HARRY’S NOTEBOOK',14,'#514556',tracking=1.4)
    s.line([(74,45),(74,H)],'#cc9d87',1.2);s.line([(79,45),(79,H)],'#d8af9a',.8)
    for y in range(128,H,44):s.line([(15,y),(W-15,y)],'#c9b9a0',.8)
    for y in (90,259,431):s.ell(25,y,12,12,'#a4937c')
    s.text(101,70,'Recovery follow-up',46,INK,'serif');return im


def notebook(t,b,mode):
    im=notebook_base().copy();s=Surface(im);elapsed=t-b['start']
    if mode=='risks':
        s.label(107,157,'KUMAR’S QUESTIONS',RUST,14)
        for i,(label,delay) in enumerate([('Logins',.82),('SSL certificates',2.46),('Scheduled jobs',4.55)]):
            if elapsed>=delay:
                y=210+i*66;s.ell(109,y+6,13,13,None,RUST,1.4);s.text(140,y,label,29,INK,'book')
    else:
        s.label(108,155,'PHASE 1',RUST,14);s.text(108,190,'Demonstrate recovery.',32,INK,'book');check(s,502,195,25,TEAL,3.0)
        s.label(108,288,'PHASE 2',RUST,14);line='Sign in. Renew the license.'
        s.text(108,330,line[:max(0,int((elapsed-.34)*24))],32,INK,'book')
    return im
