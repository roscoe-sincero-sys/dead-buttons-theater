from functools import lru_cache
import math
from PIL import Image
from artwork import Surface, ROOT, px, ease, grain, cursor, padlock, face, tickmark, dial, NAVY,DARK,STEEL,PALE,WHITE,RED,SALMON,GREEN,MINT,GOLD,RULE

PW,PH=850,500
PANEL=(30,75,PW,PH)

def cap(s,x,y,text,fill=STEEL,color=WHITE):
    w=s.tw(text,12,'monob')+19;s.rect(x,y,w,23,fill,r=4);s.label(x+9,y+6,text,color,12)

def header_monitor(c):
    c.rect(0,0,PW,33,'#3a5662');c.rect(14,9,18,12,None,'#e0e8d6',1.5,1);c.line([(18,24),(28,24)],'#e0e8d6',1.4)
    c.text(43,10,'Pinky is presenting',15,WHITE,'bold');c.text(PW-17,11,'Shared screen',13,'#cfdbd4','sans','rt')

@lru_cache(maxsize=1)
def desktop():
    im=Image.new('RGB',(px(PW),px(PH)),'#9baeba');c=Surface(im);header_monitor(c)
    c.rect(10,43,830,420,'#faf6eb','#748b93',1.0,7);c.rect(11,44,828,33,'#e1e6e1',r=5);c.line([(11,77),(838,77)],'#c2cac4');
    for i,col in enumerate(('#99aaa8','#afbab7','#bdc6be')):c.ell(25+i*13,57,7,7,col)
    padlock(c,103,53,'#627678');c.text(124,54,'payments.example.test',15,'#465f61');
    c.rect(29,94,31,31,NAVY,r=5)
    for i,h in enumerate((9,15,20)):c.rect(35+6*i,117-h,3,h,'#f2d59c')
    c.text(70,99,'Payments',23,NAVY,'bold');c.text(811,103,'Production',15,'#647675','sans','rt');c.line([(29,137),(817,137)],'#d3d8cd')
    c.label(41,169,'WEB APPLICATION','#63756c',13);c.rect(40,196,482,151,'#f4e1d5','#dbbcad',1,4);c.rect(40,196,6,151,RED,r=1);c.text(64,218,'License expired',38,'#853e30','serif');c.text(65,272,'Expiration date',16,'#806455');c.text(65,300,'Tuesday, October 13',23,'#604b41','bold')
    c.rect(551,196,236,151,'#ecebdf','#c9cdbc',1,4);c.label(576,219,'LICENSE TYPE','#617266',13);c.text(575,252,'Annual',33,NAVY,'serif');c.text(576,311,'Web application',16,'#68796b')
    c.text(42,395,'Renewal requires the account owner.',18,'#63756b')
    c.rect(10,467,830,25,'#38515d',r=2)
    for i in range(4):c.rect(23+(i%2)*6,474+(i//2)*6,5,5,'#d2e2db')
    c.text(44,474,'Windows',11,WHITE);c.text(823,474,'Pinky’s laptop',11,WHITE,'sans','rt')
    return im

def inert(c,x,y,w,label):
    c.rect(x,y,w,40,'#e4e7e4','#c2c9c5',1.2,4);padlock(c,x+12,y+13,'#959f9b');c.text(x+36,y+12,label,18,'#909997','sans')

def popup(screen,t,large=False):
    sc=1.11 if large else .96;x=99 if large else 196;y=83 if large else 105;c=screen.at(x,y,sc)
    c.rect(5,7,626,315,'#9daaa7',r=7);c.rect(0,0,626,315,'#f8f8f4','#768c92',1.3,6);c.rect(2,2,622,33,'#fffdf9',r=5)
    c.text(15,10,'Date and Time',18,NAVY,'bold');c.text(606,9,'×',20,'#5c6c6a','sans','mt');c.line([(1,37),(625,37)],'#d6dfd8')
    c.rect(18,49,120,24,'#ffffff','#bac7c1',1,3);c.text(28,56,'Date and Time',14,NAVY,'bold');c.text(154,56,'Additional Clocks',14,'#61726f');c.line([(18,75),(607,75)],'#c9d2cc')
    dial(c,94,153,47,t,'#fffdf4',RED,'#47616a');c.text(166,99,'Thursday, October 15',20,'#334d50','bold');c.text(166,130,f'10:{8+int(t)//60:02d}:{int(t)%60:02d} AM',24,'#334d50')
    inert(c,165,169,419,'Change date and time…');c.text(31,229,'Time zone',15,NAVY,'bold');c.text(165,228,'Eastern Time (US & Canada)',15,'#667873');inert(c,165,250,419,'Change time zone…');c.text(22,298,'Administrator permission required',12,'#667873')
    return [(x+sc*v,y+sc*z) for v,z in [(275,190),(551,190),(387,270)]]

def ripple(s,x,y,age,color='#c36c4b'):
    if not 0<=age<.32:return
    r=5+age*60;s.ell(x-r,y-r,2*r,2*r,None,color,2.3 if age<.19 else 1.1)

def shared(b,t,clicks):
    panel=desktop().copy();s=Surface(panel);k=b['key'];q=ease((t-b['start'])/.7)
    if k in ('trial','grey','end','rights'):
        left,right,other=popup(s,t,k in ('end','rights'));x,y=left
        if k=='trial':
            fac=ease((t-b['start']-.26)/1.2);x=130+(x-130)*fac;y=365+(y-365)*fac
        elif k=='grey':
            x+=(other[0]-x)*q;y+=(other[1]-y)*q
        elif k=='end':
            fac=ease((t-b['start'])/.63);x+=(right[0]-x)*fac;y+=(right[1]-y)*fac
        else:x,y=right
        for ck in ('trial','grey','end','rights'):ripple(s,x,y,t-clicks[ck])
    else:x=305+17*q;y=309+2*q
    cursor(s,x,y,.91);return panel

@lru_cache(maxsize=1)
def risks_bg():
    im=grain(PW,PH,'#efe2c4',511,1.45);s=Surface(im);s.rect(0,0,9,PH,GREEN);s.track(36,36,'SERVER CLOCK',14,GREEN,tracking=1.5);s.text(32,79,'What happens to…',45,NAVY,'serif');s.line([(36,153),(810,153)],'#bcae90',1.2)
    for y in (235,312,389):s.line([(35,y),(811,y)],'#cec0a2',1)
    return im

def risk_icon(s,x,y,label):
    a=s.at(x,y);color=GREEN
    if label=='Logins':
        a.ell(0,0,17,17,None,color,2.3);a.ell(5,5,4.3,4.3,color);a.line([(14,14),(29,29),(31,25),(35,26)],color,2.8)
    elif label=='SSL certificates':
        a.rect(2,0,25,27,None,color,2.1,2);a.line([(7,7),(21,7)],color,1.6);a.line([(7,12),(18,12)],color,1.6);a.ell(19,17,12,12,'#efe2c4',color,1.6);a.poly([(21,28),(20,34),(25,32),(29,35),(29,27)],color)
    else:
        a.rect(1,4,30,27,None,color,2,2);a.line([(1,12),(31,12)],color,1.6);a.line([(8,0),(8,9)],color,2);a.line([(23,0),(23,9)],color,2);tickmark(a,10,16,13,color,2.4)

def risks(t,b):
    im=risks_bg().copy();s=Surface(im);rel=t-b['start'];
    for i,(label,delay) in enumerate([('Logins',.68),('SSL certificates',2.8),('Scheduled jobs',4.75)]):
        if rel<delay:continue
        y=177+i*77;risk_icon(s,43,y+1,label);s.text(99,y+2,label,27,NAVY,'book');s.text(798,y+3,'?',25,RED,'italic','rt')
    return im

@lru_cache(maxsize=1)
def motion_card():
    im=grain(PW,PH,'#274b57',919,1.5);s=Surface(im);s.track(39,39,'MOTION FROM THE HOST',14,'#ead4ae',tracking=1.4);s.line([(39,75),(813,75)],'#718587',1)
    s.text(36,132,'Roll back the',57,WHITE,'book');s.text(33,210,'server clock?',69,'#f8cf97','italic')
    dial(s,665,245,92,0,'#f1dfb5',RED,NAVY,True);s.label(40,423,'POLL DRAFT  /  BRAIN','#cbdbce',14)
    return im

@lru_cache(maxsize=1)
def poll_base():
    w,h=1220,322;im=Image.new('RGB',(px(w),px(h)),WHITE);s=Surface(im);s.rect(0,0,w,h,WHITE,'#a9aa94',1,5)
    s.label(24,20,'MEETING POLL','#3b6062',13);s.line([(149,26),(176,26)],'#afa78e');s.text(190,19,'Started by Brain',15,'#596b68')
    s.text(23,57,'What should we do about the expired license?',34,NAVY,'serif')
    for j,(label,tint,accent) in enumerate([('Roll back the clock','#f3e1cf','#9b4f39'),('Renew the license','#e1ebda',GREEN)]):
        x=24+j*590;s.rect(x,119,577,103,tint,'#c4bdab',1,6);s.rect(x,119,5,103,accent,r=2);s.ell(x+21,155,27,27,None,accent,1.8);s.text(x+63,144,label,28,NAVY,'bold');s.text(x+64,184,'Option '+('A' if j==0 else 'B'),13,accent,'mono')
    s.line([(23,243),(1197,243)],'#d4d1bf',1);return im

@lru_cache(maxsize=48)
def flip_digit(n,previous,step,green):
    w,h=64,60;color='#2c554d' if green else '#65443d';im=Image.new('RGB',(px(w),px(h)),color);s=Surface(im)
    v=ease(step/8)
    if step<8:s.text(w/2,33-v*h,str(previous),48,WHITE,'narrow','mm')
    s.text(w/2,33+(1-v)*h,str(n),48,WHITE,'narrow','mm');s.line([(0,30),(64,30)],'#547165' if green else '#806057',.7)
    return im

def poll_panel(t,events,close):
    im=poll_base().copy();s=Surface(im);closed=t>=close;cast=int(t>=events['Pinky']);vote_a=int(t>=events['Brain']);vote_b=sum(t>=events[g] for g in ('Harry','Kumar','Pinky'));total=vote_a+vote_b
    cap(s,1073 if closed else 1090,15,'POLL CLOSED' if closed else 'POLL OPEN','#556366' if closed else GREEN)
    for j,(value,keys) in enumerate([(vote_a,('Brain',)),(vote_b,('Harry','Kumar','Pinky'))]):
        last=max((events[who] for who in keys if events[who]<=t),default=-100);phase=min(8,int((t-last)*30));
        s.asset(flip_digit(value,max(value-1,0),phase,j==1),521+j*590,141)
    # Show Pinky's choice, and then his single click on the active voting control.
    selection_time=events['Pinky']-.69
    if t>=selection_time:tickmark(s,641,158,17,GREEN,2.5)
    s.text(25,263,f'{total} of 4 votes cast',19,NAVY,'bold');s.text(25,292,'Closed by Brain' if closed else 'Live results',14,'#62716b')
    bx,by=958,255;w,h=235,48
    if closed:
        s.rect(bx,by,w,h,'#e3e6e3','#c4cac5',1.2,4);padlock(s,bx+17,by+17,'#9ca59e');s.text(bx+48,by+15,'Submit vote',19,'#909a94','bold')
    elif cast:
        s.rect(bx,by,w,h,'#d6e9d7','#9cbba5',1.0,4);tickmark(s,bx+16,by+15,16,GREEN,2);s.text(bx+47,by+15,'Vote recorded',19,GREEN,'bold')
    elif t>=selection_time:
        s.rect(bx,by,w,h,GREEN,r=4);s.text(bx+w/2,by+15,'Submit vote',19,WHITE,'bold','mt')
    else:
        s.rect(bx,by,w,h,'#e6e8e1','#c2c9be',1,4);s.text(bx+w/2,by+15,'Submit vote',19,'#8d978e','bold','mt')
    if events['Pinky']-2.45<=t<=events['Pinky']+1.08:
        if t<=selection_time:
            f=ease((t-(events['Pinky']-2.45))/1.50);cx=384+294*f;cy=232-60*f
        else:
            f=ease((t-selection_time)/.60);cx=678+400*f;cy=172+110*f
        ripple(s,cx,cy,t-events['Pinky'],GREEN);cursor(s,cx,cy,.86)
    elif closed:
        cursor(s,1103+3*math.sin(t),280,.87)
    return im

@lru_cache(maxsize=1)
def match_base():
    im=Image.new('RGB',(px(1220),px(322)),'#e4ded0');s=Surface(im)
    for j,(heading,subhead,label,note) in enumerate([('Windows','Date and Time','Change date and time…','Administrator permission required'),('Meeting poll','Vote closed','Submit vote','Closed by Brain')]):
        x=9+j*610;s.rect(x+2,14,583,294,'#b9b5a7',r=5);s.rect(x,11,583,294,'#fcfaf0','#9ca79e',1.3,5);s.rect(x+1,12,581,43,'#d9dfd8',r=4);s.label(x+19,26,heading.upper(),STEEL,15)
        s.text(x+24,79,subhead,31,NAVY,'serif');s.line([(x+24,133),(x+556,133)],'#d7dace');inert(s,x+25,163,530,label);s.text(x+27,234,note,18,'#65746c')
    return im

def match(t,begin):
    im=match_base().copy();s=Surface(im);p=ease((t-begin-.10)/1.20);cursor(s,982-598*p,186+6*math.sin(p*math.pi),.94);return im
