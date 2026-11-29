"""Draw the reminder job, correction email, and daily schedule."""

from functools import lru_cache
import sys

from PIL import Image

from story import ROOT

sys.path.extend((str(ROOT.parent/'for_the_record'), str(ROOT.parent/'all_in_favor')))
from draw import Surface, SIZE, cursor, ease, grain, padlock, px

W, H = 852, 497
INK = '#293641'
DARK = '#293641'
PAPER = '#f3e6cf'
CREAM = '#fff6e6'
RUST = '#a84d39'
AMBER = '#ebc988'
GOLD = '#f3cc83'
SALMON = '#f1ac91'
BLUE = '#355c70'
TEAL = '#366254'
MINT = '#d9e8db'
RULE = '#cbbb9e'
GRAY = '#575a56'
CAST_COLORS = {'Brain':SALMON, 'Pinky':'#a2d8d3', 'Harry':GOLD, 'Kumar':'#c9dcb1'}


def rule(s,x,y,w,color=RULE):
    s.line([(x,y),(x+w,y)],color)


def dead(s,x,y,w,label):
    s.rect(x,y,w,36,'#ddd8d0','#bdb6a9',1,4)
    padlock(s,x+12,y+10,GRAY)
    s.text(x+32,y+9,label,16,GRAY,'bold')


def mail_icon(s,x,y,w,h,ink=BLUE):
    s.rect(x,y,w,h,None,ink,1.5,2)
    s.line([(x+1,y+2),(x+w/2,y+h*.62),(x+w-1,y+2)],ink,1.3)


def window(s,name,title,subtitle):
    s.rect(0,0,W,H,PAPER)
    s.rect(0,0,W,41,DARK)
    s.ell(16,16,9,9,SALMON)
    s.text(37,11,name,17,CREAM,'bold')
    s.label(720,15,'SCREEN SHARE','#e6dbcc',12)
    s.text(29,67,title,38,INK,'serif')
    s.text(32,120,subtitle,17,GRAY)


def click_cursor(s,t,event,start,target):
    f=ease((t-event+.38)/.38)
    x=start[0]+(target[0]-start[0])*f
    y=start[1]+(target[1]-start[1])*f
    elapsed=t-event
    if 0<=elapsed<.28:
        r=6+22*elapsed/.28
        s.ell(x-r,y-r,2*r,2*r,None,RUST,1.6)
    cursor(s,x,y,.79)


@lru_cache(maxsize=2)
def job_plate(explained):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Scheduled jobs','Overdue notices')
    s.rect(28,164,493,304,CREAM,RULE,1,8)
    s.label(49,188,'TODAY’S RUN',TEAL,12)
    s.text(47,217,'2:00 AM',46,INK,'serif')
    s.rect(388,189,106,33,MINT,r=15)
    s.ell(403,202,8,8,TEAL)
    s.text(420,196,'Sent',18,TEAL,'bold')
    dead(s,334,240,160,'Cancel Run')
    rule(s,49,293,451)
    s.label(49,322,'RECIPIENTS',GRAY,12)
    s.text(48,346,'Customers with unpaid invoices',18,INK)
    if explained:
        s.text(48,437,'This run already finished.',15,RUST,'bold')

    s.rect(542,164,281,304,'#eadcc1',RULE,1,8)
    s.label(559,187,'PAYMENT PAGE',RUST,12)
    s.text(558,221,'Balance overdue',27,INK,'serif')
    s.text(557,263,'$1.00',52,INK,'serif')
    rule(s,559,333,245)
    s.text(558,352,'Payments unavailable',17,RUST,'bold')
    dead(s,558,398,249,'Pay Now')
    return im


def job(t,b,events):
    im=job_plate(b['key'] in {'sent','job'})
    if b['key'] in {'time','sent'}:
        im=im.copy()
        click_cursor(Surface(im),t,events['cancel_click'],(255,270),(418,258))
    return im


def draft(t,b,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    official=t>=by_key['official']['speech_end']-.15
    include_line=t>=by_key['ignore']['speech_end']-.12
    sent=t>=events['send']
    window(s,'Harry’s mail drafts','Correction email','Official payment template' if official else 'Plain text draft')

    s.rect(28,161,379,309,CREAM,RULE,1,7)
    s.label(48,187,'SUBJECT',TEAL,12)
    s.text(48,218,'Please disregard',28,INK,'serif')
    rule(s,48,271,339)
    s.label(48,295,'FOOTER',GRAY,12)
    if official:
        s.text(48,320,'Standard payment link',18,INK)
        dead(s,48,351,177,'Remove Footer')
    else:
        s.text(48,320,'Plain text',19,INK)
    s.rect(48,413,104,35,MINT if sent else BLUE,r=4)
    s.text(100,422,'Sent' if sent else 'Send',17,TEAL if sent else CREAM,'bold','mt')

    s.rect(429,161,394,309,'#eadcc1',RULE,1,7)
    s.label(449,188,'EMAIL PREVIEW',RUST,12)
    s.rect(447,220,358,231,CREAM,RULE,1,5)
    s.text(463,241,'Please disregard the',20,INK)
    s.text(463,265,'previous reminder.',20,INK)
    if include_line:
        s.text(463,302,'Please ignore the Pay Now button below.',15,RUST,'bold')
    if official:
        rule(s,463,336,324)
        s.rect(463,354,152,35,BLUE,r=4)
        s.text(539,363,'Pay Now',17,CREAM,'bold','mt')
        padlock(s,465,413,GRAY)
        s.label(484,414,'LOCKED BY TEMPLATE',GRAY,11)
    if b['key'] in {'remove','locked'}:
        click_cursor(s,t,events['footer_click'],(239,319),(156,368))
    return im


def slot(s,x,y,w,time,subject,correction=False):
    ink=RUST if correction else BLUE
    s.rect(x,y,w,83,'#f2ddca' if correction else CREAM,RULE,1,7)
    s.text(x+19,y+28,time,23,ink,'monob')
    s.line([(x+156,y+17),(x+156,y+66)],RULE)
    mail_icon(s,x+176,y+31,25,18,ink)
    s.text(x+216,y+28,subject,23,INK,'bold')


def schedule(t,b,by_key,events):
    im=Image.new('RGB',(px(W),px(H)))
    s=Surface(im)
    window(s,'Payment Portal','Daily mail schedule','Billing reminders')
    slot(s,28,170,792,'2:00 AM','Overdue payment notice')
    if t>=by_key['slots']['captions'][-1][0]:
        slot(s,28,275,792,'2:01 AM','Please disregard',True)
    if t>=events['book']:
        s.rect(29,388,255,42,MINT,r=4)
        s.label(44,403,'BOTH JOBS REPEAT DAILY',TEAL,12)
    if b['key']=='pause':
        s.rect(640,390,180,39,CREAM,BLUE,1.4,4)
        s.text(730,401,'Pause reminders',17,BLUE,'bold','mt')
    return im


def envelope(s,x,y,w,h,title,accent):
    s.rect(x+9,y+11,w,h,'#2b4352',r=6)
    s.rect(x,y,w,h,CREAM,INK,1.6,6)
    s.poly([(x+1,y+h-1),(x+w*.46,y+h*.36),(x+w*.54,y+h*.36),(x+w-1,y+h-1)],'#f1dfbc')
    s.line([(x+2,y+h-2),(x+w*.46,y+h*.36),(x+w*.54,y+h*.36),(x+w-2,y+h-2)],RULE,1.2)
    s.rect(x+w-76,y+16,56,65,accent,INK,1.1,3)
    s.rect(x+w-70,y+22,44,52,None,CREAM,1.2,2)
    mail_icon(s,x+w-64,y+37,32,20,CREAM)
    s.rect(x+27,y+57,w*.65,54,PAPER,RULE,1,4)
    s.text(x+40,y+72,title,25,INK,'serif')


TITLE_BG=grain(1280,720,'#ecdfc6',2201,1.55)


def title(t):
    s=Surface(TITLE_BG.copy())
    s.poly([(718,0),(1280,0),(1280,720),(672,720)],BLUE)
    s.track(61,57,'DEAD BUTTONS',16,RUST,'monob',2)
    s.text(61,89,'Debugging Theater',35,INK,'serif')
    rule(s,62,148,550)
    s.text(58,221,'Please',91,INK,'serif')
    s.text(56,330,'Disregard.',92,RUST,'italic')
    rule(s,61,584,549)
    s.label(62,614,'EPISODE 22',BLUE,16)
    envelope(s,752,171,348,176,'Overdue notice',BLUE)
    shift=34*(1-ease((t-.13)/.82))
    envelope(s,817+shift,336+shift*.45,340,169,'Please disregard',RUST)
    return s.im


def closing(t,stamp):
    s=Surface(TITLE_BG.copy())
    s.poly([(749,0),(1280,0),(1280,720),(703,720)],BLUE)
    s.track(63,73,'DEAD BUTTONS',15,RUST,'monob',2)
    s.text(63,103,'Debugging Theater',29,INK,'serif')
    s.text(57,220,'Please',80,INK,'serif')
    s.text(55,314,'Disregard.',100,RUST,'italic')
    rule(s,63,500,600)
    s.label(64,530,'EPISODE 22',BLUE,16)

    s.rect(771,153,440,407,'#283f4f',r=9)
    a=s.at(759,140)
    a.rect(0,0,440,407,CREAM,RULE,1.2,9)
    a.label(21,24,'DAILY MAIL SCHEDULE',BLUE,15)
    row=a.at(19,64,.69)
    slot(row,0,0,584,'2:00 AM','Overdue payment notice')
    slot(row,0,119,584,'2:01 AM','Please disregard',True)
    rule(a,20,247,400)
    if t>=stamp:
        y=284-5*(1-ease((t-stamp)/.18))
        a.rect(24,y,392,61,None,RUST,2.5,4)
        a.track(97,y+18,'REPEAT DAILY',23,RUST,'monob',2)
    return s.im
