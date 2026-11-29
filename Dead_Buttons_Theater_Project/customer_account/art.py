"""Illustrate the disabled account form, employee record and payment ledger."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W, H = 852, 497
INK = '#303344'
DARK = '#2e303e'
PAPER = '#f2e5d0'
CREAM = '#fff7e9'
RUST = '#aa4d3d'
WINE = '#70444f'
GOLD = '#f3cd81'
SALMON = '#f0ae93'
TEAL = '#38694e'
RULE = '#cabda5'
GRAY = '#5f605b'
CAST_COLORS = {'Brain':SALMON, 'Pinky':'#a6d8d4', 'Harry':GOLD, 'Kumar':'#c9dcb2'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def field(s,x,y,w,label,value,required=False):
    s.label(x,y,label,RUST if required else GRAY,12)
    s.rect(x,y+20,w,34,CREAM,RUST if required else RULE,1,4)
    s.text(x+12,y+28,value,17,INK if value!='Required' else GRAY)


def dead(s,x,y,w,label):
    s.rect(x,y,w,36,'#dbd6cc','#bdb7ac',1,4)
    padlock(s,x+13,y+10,GRAY)
    s.text(x+34,y+9,label,16,GRAY,'bold')


def window(s, label, title, sub):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(37,11,label,17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#ded5ca',12)
    s.text(28,67,title,38,INK,'serif')
    s.text(31,119,sub,17,GRAY)


def invoice(s,x,y,w=272):
    s.rect(x,y,w,299,'#eadcc1',RULE,1,8)
    s.label(x+19,y+19,'TEST INVOICE',RUST,12)
    s.text(x+19,y+57,'Payment due',27,INK,'serif')
    s.text(x+17,y+91,'$1.00',62,INK,'serif')
    rule(s,x+20,y+172,w-40)
    s.text(x+20,y+190,'Staff account required',17,RUST,'bold')
    dead(s,x+20,y+234,w-40,'Pay Now')


@lru_cache(maxsize=2)
def account_plate(required):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','New staff account','Staff accounts can access the payment form.')
    s.rect(27,163,502,310,'#f8edda',RULE,1,8)
    field(s,45,183,462,'ACCOUNT NAME','Customer')
    field(s,45,252,462,'ACCOUNT TYPE','Staff')
    field(s,45,321,462,'EMPLOYEE NUMBER','Required' if required else '',required)
    dead(s,45,399,211,'Create Account')
    if required:
        s.text(45,447,'Employee number required.',16,RUST,'bold')
    invoice(s,550,163)
    return im


def account(t,b,events):
    key=b['key']
    im=account_plate(key in {'employee','directory'}).copy()
    if key in {'field','employee'}:
        event=events['dead_click']
        f=ease((t-event+.36)/.36)
        x=382-247*f
        y=343+75*f
        s=Surface(im)
        if 0<=t-event<.26:
            r=6+19*(t-event)/.26
            s.ell(x-r,y-r,2*r,2*r,None,RUST,1.8)
        cursor(s,x,y,.80)
    return im


def badge(s,x,y,w=262):
    s.rect(x+5,y+8,w,214,'#cdbda0',r=9)
    s.rect(x,y,w,214,CREAM,INK,1.4,9)
    s.rect(x+1,y+10,w-2,45,WINE)
    s.track(x+18,y+25,'EMPLOYEE ID',13,CREAM,'monob',1.5)
    s.rect(x+20,y+76,77,77,'#e4c698',RULE,1,5)
    s.ell(x+43,y+87,30,30,'#be8e61')
    s.ell(x+30,y+120,56,25,'#be8e61')
    s.label(x+114,y+86,'NAME',RUST,11)
    s.text(x+113,y+108,'Customer',25,INK,'bold')
    rule(s,x+20,y+165,w-40)
    s.label(x+20,y+185,'TEMPORARY STAFF',GRAY,12)


def offer(t,b,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','New hire record','Customer · Draft')
    s.rect(27,161,498,311,CREAM,RULE,1,8)
    show_department=t>=by_key['pay']['speech_end']-.14
    show_assignment=t>=by_key['bill']['speech_end']-.18
    rate=t>=events['typed']
    field(s,46,181,458,'DEPARTMENT','Payments' if show_department else '')
    field(s,46,258,458,'FIRST ASSIGNMENT','Pay own bill' if show_assignment else '')
    field(s,46,335,458,'HOURLY RATE','$15.00 / hour' if rate else ('Required' if b['key'] in {'rate','minute'} else ''))
    s.label(47,429,'EMPLOYMENT ENDS WHEN PAYMENT CLEARS',RUST,12)
    badge(s,552,166)
    if b['key']=='orientation':
        s.rect(551,402,271,67,'#eadac3',RULE,1,6)
        s.label(565,413,'NEW HIRE ORIENTATION',RUST,12)
        s.text(563,434,'1 hour',23,INK,'bold')
    return im


def line_item(s,x,y,w,label,number,color=INK):
    s.text(x,y,label,19,INK)
    s.text(x+w-s.tw(number,20,'monob'),y,number,20,color,'monob')


def ledger(t,b,by_key):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','Payment estimate','One customer, one test invoice')
    s.rect(28,163,500,309,CREAM,RULE,1,8)
    line_item(s,49,195,454,'Customer payment','+$1.00',TEAL)
    if t>=by_key['math']['captions'][-1][0]:
        line_item(s,49,251,454,'Orientation wages','−$15.00',RUST)
    rule(s,49,308,455)
    if b['key']=='tag':
        s.rect(44,331,459,109,'#f1d8c8',r=7)
        s.label(58,352,'OWED TO CUSTOMER',RUST,13)
        s.text(57,378,'$14.00',44,RUST,'serif')
    badge(s,552,166)
    return im


TITLE_BG=grain(1280,720,'#efe0c4',2101,1.5)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(724,0),(1280,0),(1280,720),(686,720)],WINE)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(62,87,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,557)
    s.text(63,215,'The',46,INK,'serif')
    s.text(59,273,'Customer',87,INK,'serif')
    s.text(57,374,'Account.',95,RUST,'italic')
    rule(s,62,585,557)
    s.label(62,614,'EPISODE 21',WINE,16)

    s.rect(794,137,335,400,'#593748',r=9)
    s.rect(783,124,335,400,'#ecd39e',INK,1.5,9)
    s.label(804,148,'PAYMENT DUE',RUST,15)
    s.text(803,178,'$1.00',44,INK,'serif')
    for y,width in [(258,245),(290,224),(323,252)]:
        rule(s,802,y,width,'#b8a481')
    y=287+25*(1-ease((t-.14)/.68))
    a=s.at(858,y,1.25)
    badge(a,0,0,260)
    a.rect(93,-12,76,20,'#bd914b','#735d3d',1,4)
    a.rect(106,-6,50,6,'#ead08b',r=3)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(747,0),(1280,0),(1280,720),(708,720)],WINE)
    s.track(64,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(64,103,'Debugging Theater',29,INK,'serif')
    s.text(61,224,'The Customer',72,INK,'serif')
    s.text(58,311,'Account.',96,RUST,'italic')
    rule(s,64,500,602)
    s.label(64,527,'EPISODE 21',WINE,16)

    s.rect(793,119,421,492,'#553647',r=8)
    a=s.at(779,105)
    a.rect(0,0,421,492,CREAM,RULE,1,8)
    a.label(26,28,'PAYMENT RECONCILIATION',WINE,15)
    a.text(25,63,'Customer',33,INK,'serif')
    rule(a,24,120,370)
    line_item(a,25,148,370,'Customer payment','+$1.00',TEAL)
    line_item(a,25,197,370,'Orientation wages','−$15.00',RUST)
    rule(a,24,249,370)
    a.label(25,279,'OWED TO CUSTOMER',RUST,13)
    a.text(23,301,'$14.00',68,RUST,'serif')
    if t>=stamp:
        lift=4*(1-ease((t-stamp)/.17))
        a.rect(25,407-lift,370,48,None,WINE,2.4,3)
        a.track(45,421-lift,'COST OF COLLECTING $1',17,WINE,'monob',1.4)
    return s.im
