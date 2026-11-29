"""Print and phone artwork for the fictional checkout in Scan to Pay."""
import math,sys
from functools import lru_cache
from PIL import Image,ImageDraw
import qrcode
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#303144'
DARK='#26273a'
PAPER='#f1e0c0'
CREAM='#fff4dc'
RUST='#a55040'
SALMON='#f5ae91'
GOLD='#f0c782'
TEAL='#336c5e'
MINT='#e0ebdd'
BLUE='#50688a'
RULE='#cbb9a2'
CAST_COLORS={'Brain':'#f5ad91','Pinky':'#9ed8d2','Harry':'#f2c885','Kumar':'#c6d9b3'}
URL='https://payments.example.test/p/test-1042'
_q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,border=4)
_q.add_data(URL);_q.make(fit=True)
QR=_q.get_matrix()


@lru_cache(maxsize=30)
def qr_image(pixels):
    aim=max(len(QR),pixels);im=Image.new('RGB',(aim,aim),'#fffdf6');drawing=ImageDraw.Draw(im)
    size=len(QR)
    for y,row in enumerate(QR):
        for x,set_on in enumerate(row):
            if set_on:drawing.rectangle((round(x*aim/size),round(y*aim/size),round((x+1)*aim/size)-1,round((y+1)*aim/size)-1),fill='#262631')
    return im


def code(s,x,y,w):s.im.paste(qr_image(s.width(w)),s.p(x,y))


def edge(s,x,y,w,color=RULE,weight=1):s.line([(x,y),(x+w,y)],color,weight)


def check(s,x,y,w,ink=TEAL,weight=3):s.line([(x,y+w*.45),(x+w*.34,y+w*.79),(x+w,y)],ink,weight)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+23;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,text,fg,12)


def phone(s,x,y,scale=1,large=False,contents=True):
    a=s.at(x,y,scale)
    a.rect(7,10,213,385,'#90879a',r=24);a.rect(0,0,213,385,'#343347',INK,2,23)
    a.rect(8,8,197,369,'#fbf1dc',r=16);a.rect(70,8,74,15,'#343347',r=6)
    a.text(19,22,'9:41',10,'#5b5562','bold');a.rect(176,24,15,7,None,'#68616b',1,1);a.rect(178,26,10,3,'#68616b')
    if contents:
        a.label(19,54,'PAYMENTS',RUST,11);edge(a,17,76,179)
        a.text(18,95,'Scan to pay',25,INK,'serif');a.text(19,131,'Invoice TEST-1042',13,'#655f69','book')
        w=142 if large else 111
        code(a,106-w/2,160,w)
        a.text(106,311 if large else 293,'$1.00 due',21,TEAL,'serif','mt')
    a.rect(76,360,60,4,'#837986',r=2)
    return a


COVER=grain(1280,720,'#efe0bf',2230,1.98)
c=Surface(COVER);c.poly([(647,0),(1280,0),(1280,720),(554,720)],'#62596f')
c.poly([(672,0),(698,0),(610,720),(584,720)],'#7e6d84');c.line([(646,0),(554,720)],INK,2)
for i in range(16):
    for j in range(19):
        if i+j<21:c.ell(1243-j*12,43+i*13,1.75,1.75,'#948399')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,95,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,212,'EPISODE 14',RUST,16);c.text(50,256,'Scan',92,INK,'book');c.text(43,345,'to Pay.',112,RUST,'italic')
edge(c,55,506,147,INK,3.45);c.text(54,572,'The paperless test',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.14)/.63)
    a=s.at(674+49*(1-q),176+27*(1-q))
    a.rect(45,31,316,347,'#453c55',r=7);a.rect(35,23,316,347,'#f3dfaf',INK,1.7,7)
    a.label(54,45,'PAPERLESS PAYMENTS',RUST,13);edge(a,53,72,279,'#b59c75')
    a.text(54,91,'Scan this code',30,INK,'serif');code(a,59,147,173)
    p=ease((t-.63)/.69);phone(s,978+52*(1-p),212+37*(1-p),.91,True)
    if t>1.28:
        a=s.at(720,549);a.text(0,0,'Print preview',16,'#fbebc9','book')
    return im


END=grain(1280,720,'#efe1bf',1015,1.83)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,139,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,93,'Debugging Theater',24,INK,'book');s.label(1135,83,'EP. 14',RUST,16)
s.text(49,230,'Scan',76,INK,'book');s.text(44,314,'to Pay.',108,RUST,'italic');edge(s,55,471,146,INK,3.45)
s.rect(585,178,611,394,'#c3ac83',r=7);s.rect(577,169,611,394,'#fff5df','#aa9176',1.45,7)
s.rect(578,170,609,51,'#dec295',r=6);s.track(602,189,'PAYMENTS RECEIVED',15,INK,tracking=1.57)
s.label(603,251,'PAYMENTS PORTAL',RUST,13);s.text(603,285,'Invoice still unpaid',29,INK,'book');s.text(1158,282,'$0.00',29,RUST,'serif','rt')
edge(s,603,352,554)
s.label(603,383,'OFFICE PRINTER',TEAL,13);s.text(603,415,'One page printed',29,INK,'book');s.text(1158,412,'$0.10',29,TEAL,'serif','rt')
edge(s,603,482,554)


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.27);a=s.at(778,597-7*q,1.04-.04*q)
        a.rect(0,0,380,44,None,RUST,2,4);a.track(25,13,'PRINT CHARGE PAID',18,RUST,tracking=1.55)
    return im
