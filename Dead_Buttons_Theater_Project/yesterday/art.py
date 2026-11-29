"""Stationery and illustrated title cards for Friendly Reminder."""
import math
import sys
from story import ROOT

SERIES_ROOT = ROOT.parent
sys.path.extend((str(SERIES_ROOT/'for_the_record'), str(SERIES_ROOT/'all_in_favor')))
from draw import Surface, SIZE, px, ease, grain, cursor, padlock

NAVY='#182f42'
DARK='#11263a'
BLUE='#2e5c78'
BLUE_LIGHT='#a9cbd0'
RULE='#c9baa3'
PAPER='#f2e3c4'
CREAM='#fff3dc'
RUST='#a14837'
SALMON='#eea889'
GOLD='#f0ca82'
TEAL='#286d5c'
MINT='#d9e9d7'
CAST_COLORS={'Brain':'#f5ac89','Pinky':'#98d6cf','Harry':'#f4c97e','Kumar':'#c4d9b2','Support':'#a6cde6'}


def check(s,x,y,w,c,thick=3):
    s.line([(x,y+w*.42),(x+w*.31,y+w*.74),(x+w,y)],c,thick)


def envelope(s,x,y,w,h,fill='#e8c78d',ink=NAVY):
    s.rect(x,y,w,h,fill,ink,2,5)
    s.line([(x+2,y+h-4),(x+w*.40,y+h*.47)],'#ac8b68',2)
    s.line([(x+w-3,y+h-4),(x+w*.60,y+h*.47)],'#ac8b68',2)
    s.poly([(x+2,y+3),(x+w/2,y+h*.66),(x+w-2,y+3)],'#f2d6a2')
    s.line([(x+1,y+2),(x+w/2,y+h*.66),(x+w-2,y+2)],ink,2)


def bell(s,x,y,fill,scale=1):
    m=s.at(x,y,scale)
    m.ell(10.5,17,8,8,fill)
    m.ell(6.5,2,16,20,fill)
    m.poly([(6.7,8),(5,17),(2,20),(27,20),(24,17),(22,8)],fill)
    m.ell(12,-.2,5,5,fill)


def ghost_dot(s,x,y,color=SALMON):s.ell(x,y,8,8,color)


COVER=grain(1280,720,'#eedcbc',915,2.0)
cover=Surface(COVER)
cover.poly([(615,0),(1280,0),(1280,720),(568,720)],'#315779')
cover.poly([(631,0),(655,0),(608,720),(584,720)],'#4c7895')
cover.line([(616,0),(569,720)],NAVY,2)
for row in range(15):
    for col in range(19):
        if row+col<21:cover.ell(1245-col*13,54+row*13,1.7,1.7,'#66889c')
cover.track(55,60,'DEAD BUTTONS',18,NAVY,tracking=2.4);cover.text(54,94,'Debugging Theater',30,NAVY,'book')
cover.line([(55,155),(511,155)],'#bba989',1.2);cover.label(57,210,'EPISODE 05',RUST,16)
cover.text(51,263,'Friendly',77,NAVY,'book');cover.text(46,349,'Reminder.',101,RUST,'italic')
cover.line([(55,502),(209,502)],NAVY,3.5);cover.text(55,571,'The license renewal chat',26,NAVY,'book')


def title(t):
    im=COVER.copy();s=Surface(im)
    p=ease((t-.10)/.68);q=ease((t-.55)/.71);r=ease((t-1.0)/.55)
    s.poly([(695,518),(1164,550),(1228,562),(747,584)],'#23445e')
    a=s.at(797+118*(1-p),219+12*(1-p))
    a.rect(2,5,324,139,'#273f5e',r=8);a.rect(0,0,324,139,'#cee1d0',NAVY,2.0,7)
    a.rect(0,0,324,31,'#afd1bf',r=6);a.label(15,11,'CALENDAR',NAVY,12);bell(a,265,65,TEAL,1.2)
    a.text(16,61,'Daily reminder',26,NAVY,'book');a.line([(18,106),(174,106)],'#8caaa2',2)
    c=s.at(685+100*(1-q),327+13*(1-q))
    c.rect(6,9,394,183,'#273c56',r=7);envelope(c,0,0,394,183)
    d=s.at(911+53*(1-r),410+34*(1-r))
    d.rect(6,7,277,100,'#263f58',r=6);d.rect(0,0,277,100,'#fff3db',NAVY,2.1,6)
    d.rect(0,0,277,26,'#be7357',r=5);d.label(13,9,'RENEWAL',CREAM,11)
    d.text(13,47,'Payment license',24,NAVY,'bold');d.ell(230,45,27,27,'#e2ad76');d.text(244,48,'!',17,RUST,'bold','mt')
    return im


END=grain(1280,720,'#f0e1c2',529,1.8)
end=Surface(END)
end.rect(0,0,1280,22,NAVY);end.rect(0,697,1280,23,NAVY);end.line([(56,138),(1223,138)],'#bfa988',1)
end.track(53,60,'DEAD BUTTONS',17,NAVY,tracking=1.5);end.text(52,91,'Debugging Theater',24,NAVY,'book');end.label(1139,82,'EP. 05',RUST,16)
end.text(53,233,'Friendly',73,NAVY,'book');end.text(49,323,'Reminder.',94,RUST,'italic');end.line([(55,473),(200,473)],NAVY,3.5)


def closing(t,snooze):
    im=END.copy();s=Surface(im);p=ease(t/.3);d=s.at(612,184+15*(1-p));clicked=t>=snooze
    d.rect(7,9,579,337,'#c5ac84',r=7);d.rect(0,0,579,337,'#fff8ee','#a6927e',1.4,7)
    d.rect(1,1,577,54,'#2d5976',r=5);bell(d,18,13,'#e9d2a3',1.02);d.label(59,21,'CALENDAR REMINDER',CREAM,14)
    d.text(27,84,'Renew payments license',36,NAVY,'serif');d.text(28,146,'Today · 9:15 AM',21,'#506777','book')
    d.line([(27,201),(549,201)],'#d3c7b5',1)
    if not clicked:
        d.rect(27,233,191,52,'#f1eadf','#cdbfa9',1,4);d.text(122,250,'Dismiss',19,NAVY,'bold','mt')
        d.rect(381,233,167,52,BLUE,r=5);d.text(465,250,'Snooze',20,CREAM,'bold','mt')
        move=ease((t-.29)/max(.2,snooze-.33));cursor(d,349+118*move,293-31*move,.98)
    else:
        d.ell(28,243,33,33,'#e3eddf',TEAL,1);check(d,37,251,15,TEAL,2.2)
        d.text(78,244,'Snoozed until tomorrow.',26,TEAL,'bold')
        age=t-snooze
        if age<.24:
            r=8+age*50;d.ell(468-r,264-r,2*r,2*r,None,'#b99765',1.8)
    q=s.at(726,563);q.rect(0,0,430,45,None,RUST,1.8,3);q.track(17,13,'APP STATUS: LICENSE EXPIRED',16,RUST,tracking=1.0)
    return im
