from functools import lru_cache
import math
from PIL import Image
from draw import *

SW,SH=844,500
SX,SY=32,76
@lru_cache(maxsize=12)
def desktop(mode):
    im=Image.new('RGB',(px(SW),px(SH)),'#c3d5cf');s=Surface(im)
    s.rect(0,0,SW,SH,'#d5dfd5',r=6);s.rect(0,0,SW,33,'#2c5148');s.rect(13,9,18,12,None,'#e4f0da',1.5,2);s.line([(19,24),(24,24)],'#e4f0da',1.5)
    s.text(42,10,'Pinky is presenting',15,'#f1f6e6','bold');s.text(826,10,'Shared screen',13,'#c3d6c8','sans','rt')
    s.rect(9,42,826,417,'#fcfaf2','#8eaaa0',1,7);s.rect(10,43,824,31,'#ebeee5',r=6);s.line([(10,74),(834,74)],'#d2d9cb')
    for i,col in enumerate(['#9aa89e','#afb8a9','#c6cdbf']):s.ell(24+i*13,55,6,6,col)
    padlock(s,96,52,'#62776d');s.text(118,52,'payments.example.test',15,'#4a6159','sans')
    s.rect(27,90,30,29,TEAL,r=5)
    for i,hh in enumerate([8,13,18]):s.rect(33+6*i,112-hh,3,hh,'#e9edcf')
    s.text(66,97,'Payments',20,INK,'bold');s.text(807,99,'Production',14,'#60755c','sans','rt')
    s.line([(27,130),(810,130)],'#d4d9cc')
    if mode not in ('form','owner'):
        s.label(35,165,'SUBSCRIPTION','#687b6c',13);s.rect(34,192,465,142,'#f4e2d7','#d9b2a4',1,5);s.rect(34,192,5,142,'#bf6149')
        s.text(55,214,'License expired',36,'#884c3a','serif');s.text(55,266,'The web app license expired this morning.',19,'#654f45')
        s.text(55,298,'Contact the license owner to renew.',15,'#775f52')
        if mode in ('expired','dentist'):
            s.rect(533,163,268,200,'#f1f0e3','#c7cfba',1,6);s.label(553,187,'PINKY’S CALENDAR','#536a57',12);s.line([(553,212),(778,212)],'#c6cfb8');s.text(553,235,'2:00 PM',25,INK,'bold');s.text(553,277,'Dentist',23,'#375345','serif');s.text(553,314,'Root canal',17,'#60765f')
    else:
        s.label(35,151,'ACCOUNT PORTAL','#52745f',12);s.text(35,176,'License renewal',38,'#214f3e','serif');s.text(36,227,'Production web application  /  Annual license',18,'#657366');s.line([(36,261),(801,261)],'#cad4c5');
        s.label(37,286,'ACCOUNT OWNER','#5e7364',12);s.text(37,313,'Brain' if mode=='owner' else 'Signature required',35 if mode=='owner' else 27,INK,'serif');s.label(461,286,'RENEWAL STATUS','#5e7364',12);s.rect(459,309,244,35,'#f1ddac',r=4);s.text(470,319,'Awaiting owner signature',16,'#6c5426','bold');s.text(37,380,'Only the account owner can sign this renewal.',17,'#62776b');s.line([(37,416),(800,416)],'#d7ded0')
    s.rect(9,462,826,28,'#36564e',r=3)
    for xx in [21,27]:
        for yy in [470,476]:s.rect(xx,yy,5,5,'#c4dddc')
    s.text(46,470,'Windows',11,'#d5e2d7');s.text(814,470,'9:41 AM',11,'#d5e2d7','sans','rt')
    return im

def clock_window(s,t,large=False):
    mult=1.12 if large else 1.0;x=110 if large else 224;y=79 if large else 103
    c=s.at(x,y,mult);w,h=589,303
    c.rect(5,6,w,h,'#a5afa5',r=5);c.rect(0,0,w,h,'#f6f7f3','#778980',1.4,5)
    c.rect(1,1,w-2,34,'#fffefa',r=5);c.text(14,10,'Date and Time',18,'#263c35','bold');c.text(w-21,9,'×',19,'#51625a','sans','mt')
    c.rect(14,47,111,26,'#ffffff','#bfc8c0',1,2);c.text(23,54,'Date and Time',14,'#364a40','bold');c.text(138,54,'Additional Clocks',14,'#617167');c.line([(14,74),(w-15,74)],'#c5cec3')
    ax,ay=86,142;c.ell(ax-43,ay-43,86,86,'#fffef7','#7c9283',2)
    for n in range(12):
        a=n*math.pi/6; r1=32 if n%3==0 else 35;c.line([(ax+r1*math.sin(a),ay-r1*math.cos(a)),(ax+38*math.sin(a),ay-38*math.cos(a))],'#83988b',2 if n%3==0 else 1)
    for sec,ln,col,width in [(9*3600+41*60+t,21,'#345047',3.5),((41*60+t)%3600,29,'#345047',2.7),(t%60,32,'#bd6546',1.5)]:
        cycle=43200 if ln==21 else 3600 if ln==29 else 60;a=2*math.pi*sec/cycle;c.line([(ax,ay),(ax+ln*math.sin(a),ay-ln*math.cos(a))],col,width)
    c.ell(ax-2,ay-2,4,4,'#4a5d51');c.text(154,99,'Tuesday, November 24',19,'#31453a','bold');c.text(154,129,f'9:{41+int(t//60):02}:{int(t)%60:02} AM',23,'#354940')
    def button(yy,label):
        c.rect(155,yy,399,35,'#e7e8e4','#cbd0c8',1,3);padlock(c,170,yy+11,'#a5ada4');c.text(195,yy+10,label,17,'#9a9f98','sans')
    button(166,'Change date and time…');c.text(20,219,'Time zone',15,'#35483b','bold');c.text(155,219,'Eastern Time (US & Canada)',15,'#596b5e');button(242,'Change time zone…');
    c.text(20,285,'Administrator permission required',12,'#6d796f')
    return (x+mult*363,y+mult*182), (x+mult*362,y+mult*258)

def chat_card(s,progress):
    c=s.at(432,88+5*(1-ease(progress*4)));c.rect(4,5,375,314,'#a3afa2',r=8);c.rect(0,0,375,314,'#fffaf0','#a1b1a3',1.4,8);c.label(22,19,'GOOGLE MEET','#5f7c68');c.text(21,47,'In-call messages',27,INK,'serif');c.line([(20,91),(351,91)],'#d3d9c8');c.ell(20,112,32,32,'#b67827');c.text(36,121,'H',15,'#fff9e8','bold','mt');c.text(63,114,'Harry',19,INK,'bold');c.text(64,138,'Just now',12,'#687d68');c.text(22,177,'Pinky, try this one.',19,'#3a4c40');c.rect(21,218,333,52,'#e5efe0','#8cab94',1,5);c.text(42,234,'License renewal',20,'#226346','bold');c.line([(300,249),(315,234),(315,243)],'#226346',2);c.line([(307,234),(315,234)],'#226346',2)
    return (432+210,88+244)

def rings(s,x,y,age,good=False):
    if not 0<=age<.40:return
    r=6+age*56;col='#559071' if good else '#d38968';s.ell(x-r,y-r,2*r,2*r,None,col,2 if age<.24 else 1)

PAPER_PANEL=grain(SW,SH,'#f1dfba',131,2.15)
@lru_cache(maxsize=4)
def notes_base(which):
    im=PAPER_PANEL.copy();s=Surface(im);s.rect(0,0,SW,35,'#d9c191');s.label(27,11,'HARRY’S NOTEBOOK','#5c5138',12);s.text(815,10,'02 / 02',13,'#5c5138','mono','rt');
    s.line([(70,37),(70,SH)],'#d29377',1.5);s.line([(74,37),(74,SH)],'#dfac8a')
    for y in range(126,SH-5,40):s.line([(18,y),(825,y)],'#c4bd9f',1)
    for y in (85,265,446):s.ell(19,y,12,12,'#99876a');s.ell(21,y+1,8,8,'#5d5f4e')
    s.text(96,63,'Meeting minutes',46,'#293c30','serif')
    if which=='risks':
        s.label(96,155,'QUESTIONS RAISED BY KUMAR','#726641',14)
    else:
        s.label(96,155,'PROPOSED FIX','#726641',14);s.text(96,184,'Set Pinky’s laptop clock back a month.',26,'#344439','book');s.label(96,258,'OBSERVATION','#726641',14)
        if which=='mouseissue':s.text(96,289,'Mouse click audible.',26,'#344439','book');s.label(96,371,'BRAIN’S DIAGNOSIS','#805332',14)
    return im

@lru_cache(maxsize=1)
def floppy():
    im=grain(SW,SH,'#d7b06e',212,2);s=Surface(im)
    # A little 1990s physical media cutaway, lit like the cast portraits.
    for i in range(-4,10):s.poly([(i*130,-4),(i*130+27,-4),(i*130+260,503),(i*130+230,503)],'#dbb979')
    s.track(24,18,'BRAIN’S FLASHBACK',13,'#534d34',tracking=1.7)
    c=s.at(166,40,1.01);c.poly([(12,26),(34,4),(446,4),(459,17),(459,407),(445,420),(10,420)],'#ab8953');c.poly([(0,23),(21,0),(437,0),(450,13),(450,404),(436,416),(0,416)],'#163d37','#23372d',3);c.rect(22,12,405,385,None,'#527368',2,7)
    c.rect(100,1,224,126,'#a1a397','#324c43',2,4);c.rect(241,12,48,95,'#143c36','#657666',2);c.rect(108,1,8,122,'#c0beaa');c.rect(31,145,384,225,'#f4dfac','#394b39',2,4)
    c.rect(33,147,380,42,'#a34f3b');c.track(53,160,'EVALUATION COPY',14,'#fff0cf',tracking=1.7);c.text(53,202,'Shareware',44,'#404836','serif');c.text(55,266,'30 DAYS',48,'#283e35','narrow');c.line([(52,333),(390,333)],'#a4946c');c.text(56,344,'1997',16,'#6c644a','mono');c.rect(19,380,21,17,'#cfab69');c.rect(412,381,20,16,'#cfab69');return im
