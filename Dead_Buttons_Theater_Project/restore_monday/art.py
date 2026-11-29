"""Illustrate the restore console, ledger comparison, and report attachment."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W, H = 852, 497
INK = '#2c3542'
DARK = '#2e3241'
PAPER = '#f3e7d0'
CREAM = '#fff6e6'
PLUM = '#554762'
RUST = '#a44e3e'
TEAL = '#3b6955'
BLUE = '#376b9d'
MINT = '#dce8d9'
RULE = '#c5b79f'
GRAY = '#595d59'
SALMON = '#f3ac92'
GOLD = '#efcc83'
CAST_COLORS = {'Brain':SALMON, 'Pinky':'#a3d7d4', 'Harry':GOLD, 'Kumar':'#c9dcb3'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,name,title,sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,name,17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e0d8cc',12)
    s.text(29,68,title,39,INK,'serif')
    s.text(32,120,sub,17,GRAY)


def checked(s,x,y,label):
    s.rect(x,y,23,23,MINT,r=4)
    s.line([(x+6,y+11),(x+10,y+15),(x+17,y+7)],TEAL,2)
    s.text(x+34,y+3,label,20,INK,'bold')


@lru_cache(maxsize=2)
def console_plate(explained):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Server Console','Restore from backup','Payment server')
    s.rect(27,161,477,308,CREAM,RULE,1,8)
    s.label(45,182,'SNAPSHOT CALENDAR',PLUM,12)
    for i,day in enumerate(('Mon','Tue','Wed','Thu','Fri','Sat','Sun')):
        x=45+63*i
        s.text(x+28,222,day,15,PLUM if i==0 else GRAY,'bold','mt')
        s.rect(x,249,54,49,PLUM if i==0 else '#f3e9d7',RULE,1,4)
        s.text(x+27,263,str(16+i),21,CREAM if i==0 else GRAY,'mono','mt')
    rule(s,45,317,437)
    s.text(45,335,'Monday, 5:00 PM',24,INK,'bold')
    s.rect(45,385,156,39,'#dbd7ce','#bfb8ab',1,4)
    padlock(s,57,397,GRAY)
    s.text(80,396,'Restore',18,GRAY,'bold')
    if explained:
        s.text(45,441,'Approval required to restore.',15,RUST,'bold')

    s.rect(527,161,297,308,'#ede1c9',RULE,1,8)
    s.label(547,181,'RESTORE SCOPE',PLUM,12)
    s.text(546,216,'Entire server',29,INK,'serif')
    rule(s,547,264,256)
    checked(s,547,285,'Application')
    checked(s,547,328,'Database')
    rule(s,547,374,256)
    s.text(547,397,'Monday’s saved copy',18,GRAY)
    return im


def console(t,b,events):
    key=b['key']
    im=console_plate(key not in {'restore','grey','calendar'})
    if key not in {'calendar','approval'}:
        return im
    im=im.copy()
    s=Surface(im)
    event=events['restore_click']
    f=ease((t-event+.37)/.37)
    x,y=242-117*f,319+84*f
    if 0<=t-event<.27:
        radius=7+20*(t-event)/.27
        s.ell(x-radius,y-radius,2*radius,2*radius,None,RUST,1.7)
    cursor(s,x,y,.78)
    return im


def comparison(t,by_key):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    lose=t>=by_key['ledger']['start']+.35
    keep=t>=by_key['ledger']['captions'][-1][0]
    window(s,'Payment Portal','If Monday’s backup is restored','What happens to a Tuesday payment?')
    for i,(name,where) in enumerate((('App ledger','Payment server'),('Card statement','Card issuer'))):
        x=27+i*407
        s.rect(x,162,389,305,CREAM,RULE,1,8)
        s.label(x+20,181,where.upper(),PLUM,12)
        s.text(x+19,216,name,30,INK,'serif')
        rule(s,x+19,260,350)
        active=not bool(i) and lose
        box_color='#f2d9c7' if active else MINT if i and keep else '#f3e9d6'
        s.rect(x+19,282,350,97,box_color,r=5)
        s.label(x+34,300,'TUESDAY',RUST if active else PLUM,12)
        s.text(x+34,332,'Payment disappears' if active else '$1.00 payment' if i==0 else '$1.00 charge',23,
               RUST if active else INK,'bold')
        if (i and keep) or active:
            s.text(x+20,405,'Charge remains' if i else 'Record missing',17,TEAL if i else RUST,'bold')
    return im


def pictured_app(s,x,y):
    s.rect(x,y,528,277,CREAM,RULE,1,7)
    s.rect(x+2,y+1,524,38,PLUM,r=5)
    s.rect(x+2,y+32,524,8,PLUM)
    s.text(x+15,y+11,'Monday.png',16,CREAM,'mono')
    s.label(x+380,y+12,'IMAGE PREVIEW','#f0dcc8',11)
    s.text(x+24,y+64,'Payment Portal',24,INK,'bold')
    s.text(x+24,y+104,'Invoice #1102',17,GRAY)
    s.text(x+23,y+139,'$1.00',46,INK,'serif')
    s.rect(x+24,y+210,154,40,BLUE,r=5)
    s.text(x+101,y+222,'Pay Now',19,CREAM,'bold','mt')
    s.line([(x+235,y+214),(x+235,y+250)],RULE,1.1)
    s.label(x+251,y+224,'MONDAY SCREENSHOT',GRAY,12)


def picture(t,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    elapsed=t-events['snap']
    if elapsed<0:
        window(s,'Harry’s files','Monday’s screenshot','Archive · Monday')
        pictured_app(s,164,169)
    else:
        window(s,'Harry’s notes','Today’s report','Screenshot attached')
        s.rect(95,164,667,305,'#ede0c7',RULE,1,8)
        s.rect(117,187,621,42,CREAM,RULE,1,5)
        s.label(132,201,'CAPTURED TODAY',RUST,12)
        pictured_app(s.at(216,243,.79),0,0)
        if elapsed<.075:
            im=Image.blend(im,Image.new('RGB',im.size,CREAM),.53*(1-elapsed/.075))
    return im


def folder(s,x,y,w,h,label,paper,ink):
    s.rect(x+9,y+12,w,h,'#463a53',r=6)
    s.rect(x+5,y-18,w*.48,37,paper,INK,1.3,5)
    s.rect(x,y,w,h,paper,INK,1.5,6)
    s.rect(x+8,y+12,w-16,h-22,'#efdbb9',RULE,1,4)
    s.label(x+23,y+29,label,ink,14)
    rule(s,x+23,y+61,w-49,'#bca682')
    for i in range(3):
        off=84+i*17
        rule(s,x+23,y+off,w-66-i*14,'#cbb894')


TITLE_BG=grain(1280,720,'#efe1c7',2302,1.55)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(719,0),(1280,0),(1280,720),(671,720)],PLUM)
    s.track(61,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,87,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,555)
    s.text(57,225,'Restore',94,INK,'serif')
    s.text(56,340,'Monday.',102,RUST,'italic')
    rule(s,62,584,549)
    s.label(62,613,'EPISODE 23',PLUM,16)
    folder(s,794,176,345,206,'TUESDAY PAYMENTS','#cea47f',RUST)
    slide=32*(1-ease((t-.13)/.78))
    folder(s,840+slide,298+slide*.4,333,223,'MONDAY BACKUP','#ddc48d',PLUM)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(749,0),(1280,0),(1280,720),(702,720)],PLUM)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(58,219,'Restore',82,INK,'serif')
    s.text(55,312,'Monday.',103,RUST,'italic')
    rule(s,63,499,600)
    s.label(64,527,'EPISODE 23',PLUM,16)

    s.rect(784,139,428,436,'#45394f',r=9)
    a=s.at(772,127)
    a.rect(0,0,428,436,CREAM,RULE,1.2,9)
    a.label(25,24,'REPORT ATTACHMENT',PLUM,14)
    a.text(25,59,'Captured today',30,INK,'serif')
    pictured_app(a.at(25,111,.71),0,0)
    if t>=stamp:
        y=340-4*(1-ease((t-stamp)/.17))
        a.rect(25,y,379,54,None,RUST,2.4,4)
        a.track(65,y+17,'ADDED TO TODAY’S REPORT',17,RUST,'monob',1.2)
    return s.im
