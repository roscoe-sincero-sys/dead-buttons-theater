"""Draw the password form, conflicting rule cards, and help text draft."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W,H=852,497
INK='#2d3541'
DARK='#2d3541'
PAPER='#f3e6ce'
CREAM='#fff7e7'
PLUM='#65434d'
RUST='#aa4e3b'
GOLD='#f2cb83'
SALMON='#f3ab92'
TEAL='#3d6955'
GRAY='#585c58'
RULE='#c9bb9f'
CAST_COLORS={'Brain':SALMON,'Pinky':'#a3d7d3','Harry':GOLD,'Kumar':'#c9dcb4'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def window(s,label,title,subtitle):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(36,11,label,17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e7dacc',12)
    s.text(28,67,title,39,INK,'serif')
    s.text(31,121,subtitle,17,GRAY)


def dots(s,x,y,n,scale=1,ink=INK):
    for i in range(n):
        s.ell(x+i*16*scale,y,7*scale,7*scale,ink)


def save(s,x,y,width=157):
    s.rect(x,y,width,40,'#dcd7cb','#c1b8aa',1,5)
    padlock(s,x+13,y+13,GRAY)
    s.text(x+38,y+11,'Save',17,GRAY,'bold')


@lru_cache(maxsize=2)
def form_plate(length):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Reset test password','Test account')
    s.rect(28,163,503,305,CREAM,RULE,1,8)
    s.label(49,186,'NEW PASSWORD',PLUM,12)
    s.rect(49,221,460,61,CREAM,RUST,1.4,6)
    dots(s,65,248,length)
    s.text(49,315,'Maximum 15 characters.' if length==16 else 'Minimum 16 characters.',20,RUST,'bold')
    rule(s,49,358,460)
    save(s,49,385)

    s.rect(553,163,270,305,'#eddfc3',RULE,1,8)
    s.label(573,186,'CURRENT LENGTH',PLUM,12)
    s.text(572,217,str(length),84,INK,'serif')
    s.text(575,309,'characters',20,GRAY)
    rule(s,573,356,230)
    s.label(573,382,'TOO LONG' if length==16 else 'TOO SHORT',RUST,14)
    return im


def form(t,b,events):
    im=form_plate(15 if t>=events['cut'] else 16)
    if b['key'] not in {'click','max'}:
        return im
    im=im.copy()
    s=Surface(im)
    at=events['click']
    f=ease((t-at+.33)/.33)
    x,y=128-18*f,371+34*f
    if 0<=t-at<.27:
        r=6+19*(t-at)/.27
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.79)
    return im


def requirements(t,by_key):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Password requirements','Rules applied by this form')
    for x,scope,limit,value,ink in [(28,'OLD FORM','Maximum',15,PLUM),(432,'NEW POLICY','Minimum',16,TEAL)]:
        s.rect(x,162,391,306,CREAM,RULE,1,8)
        s.label(x+19,184,scope,ink,12)
        s.text(x+19,224,limit,28,INK,'serif')
        s.text(x+16,262,str(value),73,ink,'serif')
        s.text(x+111,300,'characters',23,INK)
        rule(s,x+19,354,352)
    if t>=by_key['policy']['speech_end']-.14:
        s.text(451,382,'Shipped last night',18,TEAL,'bold')
    if t>=by_key['month']['speech_end']-.17:
        s.text(47,382,'Form update ships next month',17,RUST,'bold')
    return im


def help_draft(t,b,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Harry’s notes','Password help text','Draft')
    s.rect(28,163,471,303,CREAM,RULE,1,8)
    if t>=events['type']:
        message='Use sixteen characters.'
        text=message[:1+int((t-events['type'])*64)]
        s.text(48,215,text,26,INK,'serif')
        if text==message:
            s.text(48,260,'Keep it short.',26,INK,'serif')
    rule(s,48,324,429)
    s.rect(48,355,148,37,'#e6d8be',RULE,1,5)
    s.label(61,369,'FONT SIZE',PLUM,12)
    small=b['key']=='font'
    s.text(140,366,'8 pt' if small else '12 pt',16,INK,'bold')

    s.rect(521,163,302,303,'#eddfc6',RULE,1,8)
    s.label(542,186,'PASSWORD PREVIEW',PLUM,12)
    s.rect(542,226,260,53,CREAM,RULE,1,5)
    dots(s,550,251,16,.64 if small else .91)
    s.text(543,315,'16 characters',23,INK,'bold')
    save(s,542,384)
    return im


TITLE_BG=grain(1280,720,'#efe0c4',2601,1.6)


def limit_card(s,x,y,value,label,ink):
    s.rect(x+9,y+11,346,136,'#533842',r=7)
    s.rect(x,y,346,136,CREAM,INK,1.4,7)
    s.label(x+20,y+22,label,ink,14)
    s.text(x+17,y+49,str(value),66,ink,'serif')
    s.text(x+106,y+82,'characters',23,INK)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(735,0),(1280,0),(1280,720),(684,720)],PLUM)
    s.track(62,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,88,'Debugging Theater',35,INK,'serif')
    rule(s,62,147,558)
    s.text(56,234,'Sixteen',98,INK,'serif')
    s.text(55,345,'Characters.',93,RUST,'italic')
    rule(s,62,585,552)
    s.label(63,614,'EPISODE 26',PLUM,16)
    limit_card(s,762,178,15,'FORM MAXIMUM',PLUM)
    shift=35*(1-ease((t-.22)/.78))
    limit_card(s,813+shift,354,16,'POLICY MINIMUM',TEAL)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(752,0),(1280,0),(1280,720),(709,720)],PLUM)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(57,228,'Sixteen',92,INK,'serif')
    s.text(55,331,'Characters.',91,RUST,'italic')
    rule(s,63,498,601)
    s.label(64,526,'EPISODE 26',PLUM,16)

    s.rect(781,135,430,443,'#533943',r=8)
    a=s.at(769,123)
    a.rect(0,0,430,443,CREAM,RULE,1.2,8)
    a.label(23,25,'PASSWORD PREVIEW',PLUM,15)
    a.text(23,67,'Use sixteen characters.',29,INK,'serif')
    a.text(23,111,'Keep it short.',29,INK,'serif')
    rule(a,23,167,383)
    a.label(23,195,'12 PT',GRAY,12)
    dots(a,84,197,16,1)
    a.label(23,241,'8 PT',GRAY,12)
    dots(a,84,243,16,.67)
    a.text(23,289,'16 characters',24,INK,'bold')
    if t>=stamp:
        y=348-4*(1-ease((t-stamp)/.18))
        save(a,23,y,177)
    return s.im
