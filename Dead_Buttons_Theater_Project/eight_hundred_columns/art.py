"""Draw the two payment reports and animate the search across the wide export."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2b363e'
DARK='#2b363e'
PAPER='#f2e5cd'
CREAM='#fff7e8'
SAGE='#4d6b5b'
RUST='#a64e3c'
MINT='#dce8d9'
SALMON='#eeaa90'
GOLD='#f1ca81'
GRAY='#575b56'
RULE='#c5b99e'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a3d8d4','Harry':GOLD,'Kumar':'#c9dcb1'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def column_name(index):
    result=''
    while index>0:
        index,remainder=divmod(index-1,26)
        result=chr(65+remainder)+result
    return result


def window(s,title,subtitle):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,'Payment Reports',17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e1d7c6',12)
    s.text(29,66,title,38,INK,'serif')
    s.text(31,121,subtitle,17,GRAY)


@lru_cache(maxsize=4)
def grid_plate(end,selected):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Detailed payments export','Tuesday · 800 columns')
    s.rect(701,72,121,26,'#e6dbc7',r=13)
    s.label(717,80,'READ ONLY',GRAY,12)
    s.rect(29,157,182,36,'#dbd7ce','#bdb7ac',1,4)
    padlock(s,40,168,GRAY)
    s.text(64,166,'Hide Columns',16,GRAY,'bold')

    x,y=29,216
    s.rect(x,y,793,192,CREAM,RULE,1,5)
    s.rect(x+1,y+1,39,190,'#e8dec8',r=3)
    s.text(x+20,y+90,'1',15,GRAY,'mono','mt')
    s.text(x+20,y+151,'2',15,GRAY,'mono','mt')
    if end:
        headers=('Retention class','Format version','Job ID','Notes')
        values=('Standard','v2','2174','Amount not included')
    else:
        headers=('Exported By','Exported At','Time Zone of Exported At','Batch ID')
        values=('Reporting job','3:18 PM','Eastern','218')
    ox=x+39
    for i,width in enumerate((151,143,220,240)):
        highlight=(i==0 and selected and not end) or (end and i==3)
        s.rect(ox,y+1,width,29,'#c1d6c6' if highlight else '#e9e0ca')
        s.line([(ox,y),(ox,y+192)],RULE,1)
        s.text(ox+width/2,y+7,column_name((797 if end else 1)+i),15,GRAY,'monob','mt')
        s.text(ox+11,y+45,headers[i],16,INK,'bold')
        if end and i==3:
            s.rect(ox+1,y+77,width-2,61,'#efdbbf',RULE,1)
        s.text(ox+11,y+91,values[i],17,RUST if end and i==3 else INK,'bold' if end and i==3 else 'sans')
        ox+=width
    for dy in (30,76,138):
        rule(s,x,y+dy,793)
    s.rect(30,424,791,11,'#ddd2bc',r=5)
    s.label(30,451,'COLUMNS 797–800 OF 800' if end else 'COLUMNS 1–4 OF 800',GRAY,12)
    return im


def grid(t,b,events):
    jump=ease((t-events['find']-.08)/.30)
    end=jump>.82
    selected=t>=events['hide_click']-.4
    im=grid_plate(end,selected).copy()
    s=Surface(im)
    s.rect(30+711*jump,423,80,13,SAGE,r=6)
    s.rect(230,158,376,34,CREAM,RULE,1.2,4)
    if t<events['find']:
        s.text(241,166,'Find in export',16,GRAY)
    else:
        chars=min(6,1+int((t-events['find'])*20))
        s.text(241,166,'Amount'[:chars],17,INK,'bold')
        if end:
            s.text(527,167,'1 match',15,SAGE,'bold')
    if b['key'] in {'select','locked'}:
        clicked=events['hide_click']
        move=ease((t-clicked+.33)/.33)
        x,y=130-33*move,267-92*move
        if 0<=t-clicked<.27:
            r=6+19*(t-clicked)/.27
            s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
        cursor(s,x,y,.77)
    return im


def options(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment reports','Tuesday')
    s.rect(28,162,366,303,CREAM,RULE,1,8)
    s.label(50,183,'1 COLUMN',SAGE,12)
    s.text(49,213,'Payment Totals',29,INK,'serif')
    s.rect(49,275,323,147,'#f2ead8',RULE,1,5)
    s.rect(50,276,321,44,MINT,r=4)
    s.text(63,287,'Amount',18,INK,'bold')
    s.text(62,339,'$1.00',43,SAGE,'serif')

    s.rect(417,162,407,303,'#ebdcc1',RULE,1,8)
    s.label(437,183,'800 COLUMNS',RUST,12)
    s.text(436,213,'Detailed payments export',28,INK,'serif')
    s.rect(438,276,364,109,CREAM,RULE,1,4)
    for i in range(1,9):
        x=438+i*40.4
        s.line([(x,277),(x,384)],RULE,1)
    for yy in (304,330,356):
        rule(s,438,yy,364)
    if t>=events['attach']:
        s.rect(438,401,154,32,'#edceab',r=5)
        s.label(451,410,'ATTACHED',RUST,13)
    return im


def printout(s,x,y,w,h):
    s.rect(x+9,y+11,w,h,'#3e564d',r=5)
    s.rect(x,y,w,h,CREAM,INK,1.4,5)
    s.rect(x+1,y+12,w-2,44,SAGE)
    s.track(x+19,y+25,'PAYMENTS EXPORT',14,CREAM,'monob',1.4)
    for i in range(9):
        xx=x+18+(w-36)/8*i
        s.line([(xx,y+81),(xx,y+h-21)],RULE,1)
    for i in range(5):
        yy=y+81+(h-102)/4*i
        rule(s,x+18,yy,w-36)


TITLE_BG=grain(1280,720,'#efdec1',2401,1.6)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(734,0),(1280,0),(1280,720),(685,720)],SAGE)
    s.track(61,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,88,'Debugging Theater',35,INK,'serif')
    rule(s,62,146,557)
    s.text(57,235,'Eight Hundred',78,INK,'serif')
    s.text(55,332,'Columns.',103,RUST,'italic')
    rule(s,62,584,549)
    s.label(63,614,'EPISODE 24',SAGE,16)
    printout(s,765,156,339,271)
    shift=32*(1-ease((t-.12)/.83))
    s.rect(848+shift,330,333,174,'#3d544a',r=6)
    s.rect(839+shift,319,333,174,'#ead2a0',INK,1.4,6)
    s.text(855+shift,334,'800',93,INK,'serif')
    s.label(858+shift,450,'COLUMNS',RUST,16)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(758,0),(1280,0),(1280,720),(709,720)],SAGE)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(57,234,'Eight Hundred',74,INK,'serif')
    s.text(55,331,'Columns.',100,RUST,'italic')
    rule(s,64,499,598)
    s.label(64,527,'EPISODE 24',SAGE,16)

    s.rect(778,151,431,406,'#3f574b',r=8)
    a=s.at(767,138)
    a.rect(0,0,431,406,CREAM,RULE,1.2,8)
    a.label(22,24,'REPORT ATTACHMENT',SAGE,15)
    a.text(22,62,'Detailed payments export',29,INK,'serif')
    rule(a,22,117,388)
    a.label(23,139,'COLUMN ADT',RUST,13)
    a.text(23,166,'Notes',28,INK,'bold')
    a.rect(22,207,386,60,'#f1ddbd',r=4)
    a.text(37,225,'Amount not included',22,RUST,'bold')
    if t>=stamp:
        y=306-4*(1-ease((t-stamp)/.18))
        a.rect(22,y,386,54,None,RUST,2.4,4)
        a.track(73,y+18,'800 COLUMNS ATTACHED',18,RUST,'monob',1.2)
    return s.im
