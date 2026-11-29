"""The illustrated service counter and title cards for Self-Service."""
import math,sys
from story import ROOT

SERIES=ROOT.parent
sys.path.extend((str(SERIES/'for_the_record'),str(SERIES/'all_in_favor')))
from draw import Surface,SIZE,px,ease,grain,cursor,padlock

INK='#362d2e'
DARK='#2d2528'
PAPER='#f1e1c2'
CREAM='#fff4df'
RUST='#9f4b37'
SALMON='#f6af90'
GOLD='#f0c77c'
TEAL='#326957'
MINT='#e0e9d5'
BLUE='#426881'
RULE='#cdb99f'
CAST_COLORS={'Brain':'#f4ae96','Pinky':'#98d6d0','Harry':'#f1c77e','Kumar':'#c8dcb5'}


def edge(s,x,y,w,c=RULE,thick=1):s.line([(x,y),(x+w,y)],c,thick)


def check(s,x,y,w,ink=TEAL,thick=3):s.line([(x,y+w*.46),(x+w*.33,y+w*.79),(x+w,y)],ink,thick)


def chip(s,x,y,text,bg,fg):
    w=s.tw(text,12,'monob')+23;s.rect(x,y,w,26,bg,r=4);s.label(x+11,y+8,text,fg,12)


def clock(s,x,y,r,hour=12,minute=0):
    s.ell(x-r,y-r,2*r,2*r,'#f9ecd1',INK,2.5)
    for i in range(12):
        a=i*math.pi/6;s.line([(x+r*.76*math.sin(a),y+r*.76*math.cos(a)),(x+r*.89*math.sin(a),y+r*.89*math.cos(a))],'#7a674f',2)
    h=hour*math.pi/6+minute*math.pi/360;m=minute*math.pi/30
    s.line([(x,y),(x+r*.52*math.sin(h),y-r*.52*math.cos(h))],INK,4)
    s.line([(x,y),(x+r*.72*math.sin(m),y-r*.72*math.cos(m))],RUST,2.5);s.ell(x-3,y-3,6,6,RUST)


COVER=grain(1280,720,'#efdfbc',11922,1.98)
c=Surface(COVER);c.poly([(643,0),(1280,0),(1280,720),(553,720)],'#a45f46')
c.poly([(671,0),(698,0),(607,720),(581,720)],'#bf785b');c.line([(642,0),(553,720)],INK,2)
for row in range(15):
    for col in range(19):
        if row+col<22:c.ell(1246-col*12,43+row*13,1.7,1.7,'#d09476')
c.track(54,62,'DEAD BUTTONS',18,INK,tracking=2.4);c.text(53,96,'Debugging Theater',30,INK,'book');edge(c,55,154,460,'#b6a385',1.25)
c.label(56,213,'EPISODE 11',RUST,16);c.text(50,257,'Self-',86,INK,'book');c.text(45,345,'Service.',111,RUST,'italic')
edge(c,55,505,146,INK,3.45);c.text(54,571,'The payment workaround',26,INK,'book')


def title(t):
    im=COVER.copy();s=Surface(im);q=ease((t-.10)/.65)
    a=s.at(666+61*(1-q),175+31*(1-q));a.poly([(22,63),(455,17),(489,331),(48,381)],'#c88c61',INK,1.5)
    a.rect(35,53,468,319,'#75483b',r=8);a.rect(25,42,468,319,'#f8e9c5',INK,2.1,8)
    a.rect(26,43,466,46,'#dfbd89',r=6);a.track(47,59,'PAYMENTS COUNTER',14,INK,tracking=1.7)
    a.rect(47,117,418,104,'#375e4e',INK,1.25,6)
    a.text(65,134,'Open 24 hours',37,CREAM,'serif');a.text(67,185,'Customer portal',18,'#d6e4ce','book')
    p=ease((t-.80)/.48);a.line([(257,222),(257+8*(1-p),245)],INK,1.5)
    r=a.at(165+14*(1-p),247+17*(1-p));r.rect(4,4,208,70,'#b59d72',r=4);r.rect(0,0,208,70,'#f0d39d',INK,1.5,4)
    r.text(104,21,'Call back soon',24,INK,'serif','mt');clock(a,93,282,33,12,0)
    return im


END=grain(1280,720,'#eee0bf',1182,1.82)
s=Surface(END);s.rect(0,0,1280,22,INK);s.rect(0,697,1280,23,INK);edge(s,55,140,1168)
s.track(55,64,'DEAD BUTTONS',17,INK,tracking=1.5);s.text(55,94,'Debugging Theater',24,INK,'book');s.label(1134,84,'EP. 11',RUST,16)
s.text(49,231,'Self-',73,INK,'book');s.text(44,315,'Service.',105,RUST,'italic');edge(s,55,474,146,INK,3.45)
s.rect(587,181,617,410,'#c4ad85',r=7);s.rect(578,171,617,410,'#fff6e1','#ab9274',1.5,7)
s.rect(579,172,615,50,'#dfc297',r=6);s.track(602,190,'SELF-SERVICE PAYMENTS',15,INK,tracking=1.7)
s.text(602,253,'Open 24 hours',38,TEAL,'serif');s.text(604,308,'Request a payment anytime.',20,'#5d6b60','book');edge(s,602,354,567)
for i,(label,value,col) in enumerate([('Request','Complete',TEAL),('Assigned to','Pinky · At lunch',INK),('Payment','Unpaid',RUST)]):
    y=380+i*53;s.text(604,y,label,21,INK,'book');s.text(1167,y,value,21,col,'bold','rt')


def closing(t,stamp):
    im=END.copy();s=Surface(im)
    if t>=stamp:
        q=ease((t-stamp)/.24);a=s.at(755,615-7*q,1.033-.033*q)
        a.rect(0,0,414,42,None,RUST,1.9,3);a.track(21,13,'AWAITING A CALLBACK',17,RUST,tracking=1.7)
    return im
