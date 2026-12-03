#!/usr/bin/env python3
"""ONE DAY, EVERYWHERE - Thursday 3 December 2026. Night-atlas news page, drawn scenes."""
import math, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BASE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(BASE, "fonts")
def F(name, size): return ImageFont.truetype(os.path.join(FD, name), size)
SB = "LiberationSans-Bold.ttf"; SR = "LiberationSans-Regular.ttf"
EB = "LiberationSerif-Bold.ttf"; ER = "LiberationSerif-Regular.ttf"

BG=(5,38,45); DEEP=(3,26,32); CREAM=(250,242,218); CARD=(253,248,231)
INK=(16,34,38); MUT=(90,105,105); RED=(198,38,32); AMBER=(242,168,36)
TEAL=(14,116,124); SKY=(126,200,214); SAND=(238,220,178); GREEN=(74,140,84)

img = Image.new("RGB",(W,H),BG); d = ImageDraw.Draw(img,"RGBA")

def tw(t,f): return d.textlength(t,font=f)
def wrap(t,f,maxw):
    words,lines,cur=t.split(),[],""
    for w in words:
        s=(cur+" "+w).strip()
        if tw(s,f)<=maxw or not cur: cur=s
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,f,fill=INK,anchor="la",spacing=2):
    d.multiline_text((x,y),t,font=f,fill=fill,anchor=anchor,spacing=spacing)
def para(x,y,t,f,maxw,fill=INK,lh=None,maxlines=9):
    lh=lh or f.size+3
    for i,ln in enumerate(wrap(t,f,maxw)[:maxlines]):
        d.text((x,y+i*lh),ln,font=f,fill=fill)
    return y+min(len(wrap(t,f,maxw)),maxlines)*lh
def rrect(box,r,fill,outline=None,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def pill(x,y,t,fill):
    f=F(SB,9); w=tw(t,f)+14
    rrect([x,y,x+w,y+15],7,fill); d.text((x+w/2,y+7.5),t,font=f,fill=(255,255,255),anchor="mm")
    return x+w
def disc(x,y,n,r=11):
    d.ellipse([x-r,y-r,x+r,y+r],fill=RED,outline=(255,255,255),width=2)
    d.text((x,y),str(n),font=F(SB,12 if n<10 else 10),fill=(255,255,255),anchor="mm")
def stat_label(x,y,t):
    f=F(SB,15); w=tw(t,f)+14
    rrect([x,y,x+w,y+22],4,RED); d.text((x+7,y+3),t,font=f,fill=(255,255,255))

# ---------- scenes (literal, drawn) ----------
def scene(n,x,y,w,h):
    global d
    if h<70:  # draw tier-2 scenes at lead size, scale down (keeps proportions)
        tmp=Image.new("RGB",(330,80),BG); keep=d; d=ImageDraw.Draw(tmp,"RGBA")
        scene(n,0,0,330,80); d=keep
        img.paste(tmp.resize((int(w),int(h)),Image.LANCZOS),(int(x),int(y))); return
    # sky bands per story
    skies={1:(70,90,110),2:(24,34,64),3:(250,150,70),4:(150,190,205),5:(210,205,180),
           6:(120,170,190),7:(245,205,150),8:(90,120,150),9:(225,218,195),10:(200,215,225),
           11:(30,50,90),12:(18,28,58),13:(8,12,38)}
    d.rectangle([x,y,x+w,y+h],fill=skies[n])
    cx,cy=x+w/2,y+h/2
    if n==1:  # burning mall
        d.rectangle([x+18,y+h-16,x+w-18,y+h-4],fill=(60,60,60))
        d.rectangle([x+30,y+26,x+w-30,y+h-14],fill=(225,215,195))
        for i in range(5): d.rectangle([x+42+i*(w-84)//4,y+38,x+58+i*(w-84)//4,y+h-24],fill=(90,140,170))
        d.polygon([(x+24,y+28),(cx,y+8),(x+w-24,y+28)],fill=(120,60,45))
        for i,fx in enumerate(range(int(x+45),int(x+w-40),26)):
            fh=20+((i*13)%16); d.polygon([(fx,y+30),(fx+9,y+30-fh),(fx+18,y+30)],fill=(245,120,25))
            d.polygon([(fx+5,y+30),(fx+9,y+30-fh+9),(fx+13,y+30)],fill=(255,205,60))
        for i in range(4): d.ellipse([x+55+i*38,y+2,x+85+i*38,y+20],fill=(70,70,75,190))
    elif n==2:  # Riyadh tower + falling oil price
        for i,bw in enumerate([34,52,30]):
            bx=x+22+i*46; d.rectangle([bx,y+h-58-i*8,bx+bw,y+h-4],fill=(200,185,160) if i==1 else (150,150,160))
            for r in range(4):
                for c in range(3): d.rectangle([bx+5+c*11,y+h-50-i*8+r*11,bx+11+c*11,y+h-44-i*8+r*11],fill=(255,220,120))
        d.ellipse([x+w-72,y+10,x+w-40,y+42],fill=(245,235,200))  # moon
        d.line([x+w-88,y+18,x+w-30,y+52],fill=RED,width=5)  # debris streak
        d.polygon([(x+w-30,y+52),(x+w-44,y+50),(x+w-34,y+40)],fill=AMBER)
        d.line([x+16,y+h-8,x+w-16,y+h-8],fill=AMBER,width=3)
    elif n==3:  # hot Earth + thermometer
        d.ellipse([cx-34,cy-30,cx+34,cy+38],fill=(60,140,200),outline=(255,255,255),width=2)
        d.polygon([(cx-28,cy-12),(cx-6,cy-24),(cx+2,cy-4),(cx-14,cy+8),(cx-26,cy+2)],fill=GREEN)
        d.polygon([(cx+8,cy+2),(cx+28,cy-8),(cx+24,cy+20),(cx+10,cy+24)],fill=GREEN)
        for r in (44,54):
            d.arc([cx-r,cy-r+4,cx+r,cy+r+4],200,340,fill=RED,width=4)
        tx=x+w-30; d.rounded_rectangle([tx,y+8,tx+13,y+h-22],6,fill=(255,255,255))
        d.rectangle([tx+3,y+18,tx+10,y+h-22],fill=RED); d.ellipse([tx-3,y+h-28,tx+16,y+h-9],fill=RED)
    elif n==4:  # train home
        d.rectangle([x,y+h-18,x+w,y+h],fill=(80,95,80))
        d.line([x+6,y+h-14,x+w-6,y+h-14],fill=(40,40,40),width=3)
        for i in range(8): d.line([x+12+i*24,y+h-18,x+8+i*24,y+h-9],fill=(90,70,50),width=3)
        d.rounded_rectangle([x+14,y+22,x+w-34,y+h-20],8,fill=(180,40,40))
        for i in range(5): d.rectangle([x+24+i*30,y+30,x+44+i*30,y+46],fill=(255,240,190))
        d.rectangle([x+w-34,y+30,x+w-12,y+h-20],fill=(120,25,25))
        d.ellipse([x+26,y+h-24,x+42,y+h-8],fill=(30,30,30)); d.ellipse([x+w-52,y+h-24,x+w-36,y+h-8],fill=(30,30,30))
        d.polygon([(x+8,y+34),(x+30,y+10),(x+52,y+34)],fill=(60,90,70))
    elif n==5:  # senate + chip
        d.polygon([(x+18,y+24),(cx-14,y+8),(x+w-46,y+24)],fill=(240,238,230))
        for i in range(5):
            px=x+28+i*((w-90)//4); d.rectangle([px,y+26,px+9,y+h-16],fill=(245,243,235))
        d.rectangle([x+16,y+h-16,x+w-44,y+h-6],fill=(220,216,200))
        bx,by=x+w-54,y+26; d.rectangle([bx,by,bx+30,by+30],fill=(20,60,90),outline=AMBER,width=2)
        d.rectangle([bx+9,by+9,bx+21,by+21],fill=AMBER)
        for i in range(4):
            d.line([bx+4+i*8,by-6,bx+4+i*8,by],fill=AMBER,width=2); d.line([bx+4+i*8,by+30,bx+4+i*8,by+36],fill=AMBER,width=2)
    elif n==6:  # Himalaya flood
        d.polygon([(x+4,y+h-22),(x+52,y+8),(x+96,y+h-22)],fill=(235,240,245))
        d.polygon([(x+70,y+h-22),(x+122,y+16),(x+w-6,y+h-22)],fill=(200,215,225))
        d.polygon([(x+40,y+24),(x+52,y+8),(x+64,y+24),(x+54,y+20),(x+47,y+26)],fill=(255,255,255))
        d.rectangle([x,y+h-24,x+w,y+h],fill=(45,120,175))
        for i in range(5):
            wy=y+h-18+i*4; d.arc([x+8+i*34,wy,x+40+i*34,wy+9],180,360,fill=(200,235,255),width=2)
        d.rectangle([x+18,y+h-38,x+44,y+h-22],fill=(190,120,80)); d.polygon([(x+14,y+h-38),(x+31,y+h-48),(x+48,y+h-38)],fill=(120,60,40))
    elif n==7:  # parliament seats arc
        d.ellipse([cx-16,y+6,cx+16,y+34],fill=(240,235,220)); d.rectangle([cx-2,y+0,cx+2,y+10],fill=RED)
        d.rectangle([x+24,y+30,x+w-24,y+40],fill=(235,225,205))
        for row in range(3):
            for i in range(11-row*2):
                a=math.pi*(0.12+0.76*i/max(1,10-row*2)); r=58-row*15
                px,py=cx+r*math.cos(a)*1.45,y+h-8-r*math.sin(a)*0.62
                d.ellipse([px-5,py-5,px+5,py+5],fill=RED if i%3==0 else TEAL)
    elif n==8:  # flooded tents, rain
        for i in range(14):
            rx=x+8+i*14; d.line([rx,y+4,rx-6,y+22],fill=(210,235,255),width=2)
        for i,tx in enumerate([x+14,x+72,x+128]):
            d.polygon([(tx,y+h-16),(tx+24,y+h-42),(tx+48,y+h-16)],fill=(235,230,215) if i!=1 else AMBER)
            d.polygon([(tx+18,y+h-16),(tx+24,y+h-30),(tx+30,y+h-16)],fill=(90,80,70))
        d.rectangle([x,y+h-17,x+w,y+h],fill=(55,115,165))
        for i in range(5): d.arc([x+6+i*38,y+h-14,x+38+i*38,y+h-4],180,360,fill=(210,240,255),width=2)
    elif n==9:  # bill document, unsigned
        d.rectangle([cx-30,y+6,cx+30,y+h-8],fill=(255,253,245),outline=(160,150,130))
        for i in range(5): d.line([cx-20,y+18+i*9,cx+20,y+18+i*9],fill=(150,150,150),width=2)
        d.text((cx,y+h-22),"?",font=F(EB,22),fill=RED,anchor="mm")
        d.line([cx+34,y+h-12,cx+52,y+22],fill=(40,40,90),width=4)  # pen waiting
        d.polygon([(cx+52,y+22),(cx+58,y+14),(cx+60,y+24)],fill=AMBER)
    elif n==10:  # 48 v 46 bars
        for i,(v,c) in enumerate([(48,TEAL),(46,RED)]):
            bx=x+34+i*78; bh=v*0.95
            d.rectangle([bx,y+h-14-bh,bx+46,y+h-14],fill=c)
            pass
        d.line([x+14,y+h-14,x+w-14,y+h-14],fill=INK,width=3)
        d.text((x+w-52,y+12),"BLOCS",font=F(SB,10),fill=MUT,anchor="mm")
    elif n==11:  # atom shield
        d.polygon([(cx-30,y+8),(cx+30,y+8),(cx+30,y+34),(cx,y+h-6),(cx-30,y+34)],fill=(24,70,120),outline=AMBER,width=3)
        d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=AMBER)
        for a in (0,60,120):
            pts=[]
            for t in range(37):
                th=t/36*2*math.pi; ex,ey=24*math.cos(th),10*math.sin(th)
                ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
                pts.append((cx+ex*ca-ey*sa,cy+ex*sa+ey*ca))
            d.line(pts,fill=(180,225,255),width=2)
    elif n==12:  # lock + circuit
        for i in range(5):
            d.line([x+12,y+12+i*13,x+w-12,y+12+i*13],fill=(50,90,140),width=1)
            d.ellipse([x+20+i*36,y+9+i*13,x+27+i*36,y+16+i*13],fill=SKY)
        d.arc([cx-18,y+12,cx+18,y+48],180,360,fill=(220,225,230),width=6)
        rrect([cx-26,y+30,cx+26,y+h-8],6,AMBER)
        d.ellipse([cx-6,y+40,cx+6,y+52],fill=INK); d.rectangle([cx-3,y+48,cx+3,y+60],fill=INK)
    elif n==13:  # Clipper flyby
        for i in range(26):
            sx=x+((i*47)%int(w)); sy=y+((i*29)%int(h)); d.ellipse([sx,sy,sx+2,sy+2],fill=(255,255,255))
        d.ellipse([x+8,y+h-34,x+64,y+h+22],fill=(60,140,200))
        d.arc([x+4,y+6,x+w-8,y+h+16],300,80,fill=AMBER,width=2)
        sx,sy=x+w-58,y+22
        d.rectangle([sx,sy,sx+26,sy+14],fill=(225,225,225))
        d.rectangle([sx-30,sy+2,sx-4,sy+12],fill=(50,90,170)); d.rectangle([sx+30,sy+2,sx+56,sy+12],fill=(50,90,170))
        d.line([sx+13,sy+14,sx-6,y+h-26],fill=(255,255,255),width=1)

# ---------- masthead ----------
d.rectangle([0,0,W,96],fill=DEEP)
d.rectangle([0,96,W,100],fill=AMBER)
text(W/2,7,"O N E   D A Y ,   E V E R Y W H E R E",F(SB,15),AMBER,anchor="ma")
# date: largest element, fit full width
ds="THURSDAY 3 DECEMBER 2026"; size=64
while tw(ds,F(EB,size))>992: size-=1
text(W/2,26,ds,F(EB,size),(255,255,255),anchor="ma")
text(W/2,101,"33 STORIES  ·  13 DRAWN  ·  SOURCES NAMED  ·  ALL TIMES UTC  ·  SCENES DRAWN, NOT PHOTOGRAPHS",
     F(SB,12.5 if False else 13),CREAM,anchor="ma")

# ---------- timeline ----------
ty=122; d.rectangle([8,ty,1016,ty+40],fill=(10,64,74),outline=(38,120,130))
text(14,ty+3,"UTC TIMELINE",F(SB,10),AMBER)
tl=[("22:59 Wed","Riyadh debris"),("Thu am","Kyiv mall, 5 dead"),
    ("07:13","Brent $94.71"),("09:42","STOXX +0.2%"),
    ("15:00","Huang hearing"),("20:14","Clipper scheduled")]
for i,(tm,lb) in enumerate(tl):
    x=14+i*167
    if i: d.line([x-7,ty+6,x-7,ty+34],fill=(38,120,130),width=1)
    text(x,ty+14,tm,F(SB,12),(255,255,255))
    off=tw(tm,F(SB,12))+7
    para(x+off,ty+15,lb,F(SR,10),160-off,SKY,lh=11,maxlines=2)

# ---------- day in numbers ----------
ny=166; d.rectangle([8,ny,1016,ny+38],fill=CREAM)
text(14,ny+3,"THE DAY IN NUMBERS",F(SB,10),RED)
nums=[("5","Kyiv dead Thu"),("24-25","Wed Ukraine toll"),("2.05°C","November anomaly"),
      ("3,915","Nepal declared dead"),("177-65","India upper-house vote"),("20,000+","Gaza tents flooded")]
for i,(v,lb) in enumerate(nums):
    x=14+i*167
    if i: d.line([x-7,ny+6,x-7,ny+32],fill=SAND,width=2)
    text(x,ny+14,v,F(EB,19),INK); para(x+tw(v,F(EB,19))+6,ny+16,lb,F(SR,10),86,MUT,lh=11,maxlines=2)

# ---------- leads ----------
leads=[
 (1,"UKRAINE · KYIV","KYIV MALL HIT, 5 DEAD THURSDAY","5 KILLED THU","CONFIRMED","AP · Reuters",
  "Missile set Oasis mall ablaze: 4 killed there, a 5th elsewhere in Kyiv, 23 wounded. Wed toll 24-25.",
  "WHY: third straight day of daytime strikes on cities."),
 (2,"GULF · RIYADH / OIL","RIYADH TOWER HIT; BRENT $94.71","$94.71","CONFIRMED","AFP · Reuters",
  "Debris tore Taawanyah Tower, 4 hurt - first hit in Riyadh centre. Brent $95.53 to $94.71 by 07:13.",
  "WHY: Gulf shipping fears meet rising supply."),
 (3,"PLANET · CLIMATE","NOVEMBER FIRST MONTH ABOVE 2°C; RECORD EL NIÑO","2.05°C","OFFICIAL","WMO · Copernicus",
  "Strongest El Niño on record; Nov 2.05°C above pre-industrial. One month, not the long-term limit.",
  "WHY: heat, drought and flood risks into 2027."),
]
ly=208; lh=192
for i,(n,kick,head,stat,tag,src,body,why) in enumerate(leads):
    x=8+i*338; w=330
    rrect([x,ly,x+w,ly+lh],8,CARD)
    scene(n,x+4,ly+4,w-8,74); stat_label(x+10,ly+52,stat); disc(x+20,ly+20,n,12)
    text(x+12,ly+82,kick,F(SB,10),RED)
    yy=para(x+12,ly+94,head,F(EB,16),w-24,INK,lh=18,maxlines=2)
    yy=para(x+12,yy+1,body,F(SR,11),w-24,(45,60,62),lh=13,maxlines=3)
    para(x+12,ly+lh-34,why,F(SB,10),w-24,TEAL,lh=12,maxlines=2)
    pill(x+12,ly+lh-17,tag,TEAL if tag!="OFFICIAL" else (120,90,10))
    text(x+w-12,ly+lh-15,src,F(SB,10),MUT,anchor="ra")

# ---------- tier 2 ----------
tier=[
 (4,"CHINA / N. KOREA","Kim visit concluded, believed train home","44 YRS","OFFICIAL","Reuters",
  "First state visit in 44 yrs ends; arrival home not confirmed."),
 (5,"USA · SENATE","Huang live before Senate","15:00 UTC","CONFIRMED","Reuters · NPR",
  "Nvidia chief denies diverting restricted chips; no verdict yet."),
 (6,"NEPAL","3,915 missing declared dead; toll 5,366","5,366","OFFICIAL","NDRRMA · BBC",
  "Aug flood missing legally declared dead Thu; 1,370 still missing."),
 (7,"INDIA · PARLIAMENT","Upper house 177-65: delimitation + women","850 SEATS","CONFIRMED","Hindu BL · LawBeat",
  "Lok Sabha ceiling to 850; needs state ratification, not yet law."),
 (8,"GAZA · STORM","20,000+ tents flooded; boy, 5, drowned","20,000+","REPORTED","Al Jazeera · BBC",
  "Winter storm swamps 67 displacement sites, 4,902 families hit."),
 (9,"USA · EPSTEIN BILL","Epstein bill: Trump still silent","419-4","CONFIRMED","CNN",
  "House 419-4, Senate unanimous; White House: 'will review'."),
 (10,"ISRAEL","Eisenkot back on track, 48 v 46","48 v 46","CONFIRMED","Reuters",
  "Bennett partners break ranks to negotiate with Eisenkot."),
 (11,"DENMARK / FRANCE","Nuclear deterrence declaration","DECLARATION","OFFICIAL","Reuters",
  "Frederiksen-Macron intent signed; no weapons on Danish soil."),
 (12,"TECH · ENCRYPTION","Big Tech + NSA post-quantum alarm","NOT BROKEN","CONFIRMED","Reuters · CNN",
  "Migrate to post-quantum crypto fast; no immediate widespread threat."),
 (13,"SPACE · NASA","Europa Clipper flyby 20:14 UTC scheduled","3,200 KM","FORECAST","NASA",
  "Closest approach tonight W of Africa; Jupiter arrival Apr 2030."),
]
gy=404; gh=122
for i,(n,kick,head,stat,tag,src,body) in enumerate(tier):
    col,row=i%5,i//5; x=8+col*202; w=196; y=gy+row*(gh+6)
    rrect([x,y,x+w,y+gh],7,CARD)
    scene(n,x+3,y+3,w-6,42); stat_label(x+8,y+23,stat); disc(x+17,y+16,n,10)
    text(x+9,y+46,kick,F(SB,9),RED)
    yy=para(x+9,y+55,head,F(EB,12),w-18,INK,lh=13,maxlines=2)
    para(x+9,max(yy+1,y+82),body,F(SR,10),w-18,(45,60,62),lh=11,maxlines=2)
    pill(x+9,y+gh-17,tag,TEAL if tag in("CONFIRMED",) else (150,95,10) if tag in("OFFICIAL","FORECAST") else (140,80,30))
    text(x+w-9,y+gh-15,src,F(SB,8.5 if False else 9),MUT,anchor="ra")

# ---------- map ----------
my=658; mh=126
rrect([8,my,1016,my+mh],8,(10,58,70),outline=(38,120,130))
text(16,my+5,"WHERE IT HAPPENED — PINS = STORY NUMBERS 1-13",F(SB,11),AMBER)
text(1008,my+5,"3 = planet · 12 = global · 13 = space, W of Africa",F(SR,10),SKY,anchor="ra")
mx0,my0,mx1,my1=16,my+24,1008,my+mh-6
def proj(lon,lat): return (mx0+(lon+180)/360*(mx1-mx0), my0+(72-lat)/114*(my1-my0))
for glon in range(-150,181,30):
    gx,_=proj(glon,0); d.line([gx,my0,gx,my1],fill=(22,84,98),width=1)
for glat in (-30,0,30,60):
    _,gyy=proj(0,glat); d.line([mx0,gyy,mx1,gyy],fill=(22,84,98),width=1)
# simplified continent polygons (lon,lat)
conts=[
 [(-168,66),(-140,70),(-125,72),(-110,68),(-95,69),(-85,66),(-80,73),(-75,62),(-65,60),(-55,52),(-65,45),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-88,16),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-162,58)],
 [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-68,-50),(-69,-54),(-71,-54),(-74,-50),(-73,-44),(-72,-37),(-70,-30),(-70,-20),(-75,-15),(-77,-12),(-80,-5),(-80,1),(-77,4)],
 [(-17,15),(-10,31),(0,36),(10,37),(11,34),(20,32),(30,31),(34,28),(35,24),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(36,-18),(33,-26),(28,-33),(20,-35),(17,-32),(14,-22),(12,-15),(13,-8),(9,-1),(9,4),(4,6),(-3,5),(-8,5),(-13,8),(-17,12)],
 [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(170,60),(158,52),(142,50),(140,40),(129,33),(122,31),(120,25),(110,20),(109,12),(104,8),(100,6),(98,10),(94,17),(92,21),(88,22),(86,20),(80,15),(77,8),(73,16),(72,20),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(43,12),(40,15),(38,22),(35,29),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,43),(-2,37),(-9,37),(-9,43)],
 [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(135,-35),(138,-36),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(151,-20),(149,-15),(146,-11),(142,-11),(142,-15),(141,-18),(136,-15),(135,-12),(132,-11),(126,-14),(122,-17),(118,-20)],
 [(-45,60),(-42,65),(-50,70),(-55,71),(-58,76),(-45,80),(-30,82),(-22,76),(-20,70),(-30,68),(-40,63)],
 [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,45),(138,40),(135,35),(131,33)],
]
shades=[(46,122,96),(52,132,88),(150,128,74),(58,118,104),(168,128,84),(210,225,230),(58,118,104)]
for poly,sh in zip(conts,shades):
    pts=[proj(lon,lat) for lon,lat in poly]
    d.polygon(pts,fill=sh); d.line(pts+[pts[0]],fill=(190,230,205),width=2)
pins=[(1,30.5,50.4),(2,46.7,24.6),(3,-150,-8),(4,117.2,39.1),(5,-77,38.9),(6,85.3,27.7),
      (7,77.2,28.6),(8,34.4,31.5),(9,-70,33),(10,35.2,31.8),(11,12.5,55.7),(12,-32,-24),(13,-22,14)]
off={1:(0,-2),8:(-13,7),10:(14,8),2:(10,6),11:(0,-3)}
for n,lon,lat in pins:
    px,py=proj(lon,lat); ox,oy=off.get(n,(0,0))
    if ox or oy: d.line([px,py,px+ox,py+oy],fill=(255,255,255),width=1)
    disc(px+ox,py+oy,n,9)

# ---------- briefs 14-33 ----------
briefs=[
 ("EU-MERCOSUR","council meets Montevideo, no outcome yet; quotas unresolved","Reuters"),
 ("EUROPE MARKETS","STOXX +0.2% intraday 09:42 GMT - not Thursday's close","Reuters"),
 ("HORMUZ","Iran claims tanker hit sea mine; unverified, vessel unnamed","Reuters"),
 ("USA / NOBEL","Trump attacks Nobel chair ouster (decision Wed)","Reuters"),
 ("BOTSWANA","41 elephants dead near Gope mine; water pump failure probed","Govt stmt"),
 ("GULF MARKETS","Saudi/Qatar stocks ease Thu on shipping worries","Reuters"),
 ("UKRAINE","Kharkiv overnight strike injures 9","Reuters"),
 ("YEMEN","Sanaa outskirts strikes kill 2 - Houthi health ministry claim","AP"),
 ("GERMANY","summons Russian ambassador over embassy drone damage","Reuters"),
 ("S. KOREA","Kim Keon Hee 5-year term upheld (3 Dec)","Yonhap"),
 ("VATICAN","Pope on West Bank (2 Dec statement)","Vatican"),
 ("SPACE","Gaia star map release (2 Dec)","ESA"),
 ("FOOTBALL","CAF: Hakimi African Player of Year (2 Dec eve)","Reuters"),
 ("LEBANON","Beirut Hezbollah protests, 2nd night (2 Dec)","Reuters"),
 ("SUDAN","UAE quits Sudan Quad (2 Dec)","Reports"),
 ("MAURITANIA","boat: IOM verifying; 4 deaths recorded, 224 unconfirmed","IOM"),
 ("AUSTRALIA","heatwave forecast ahead","BOM"),
 ("USA","Rubio 'metastasise' warning (2 Dec)","State Dept"),
 ("USA · COURT","AR-15 case argued at Supreme Court (2 Dec)","AP"),
 ("ASIA MARKETS","shares mixed as Fed path weighed","Reuters"),
]
by=788; bh=126
rrect([8,by,1016,by+bh],8,CREAM)
text(16,by+4,"BRIEFS 14-33 — THE REST OF THE DAY, DATE-LABELLED",F(SB,11),RED)
for i,(reg,txt,src) in enumerate(briefs):
    col,row=i//10,i%10; x=16+col*502; y=by+20+row*10.4
    d.text((x,y),str(14+i),font=F(SB,10),fill=RED)
    d.text((x+24,y),reg,font=F(SB,10),fill=INK)
    rx=x+24+tw(reg,F(SB,10))+7
    d.text((rx,y),"- "+txt,font=F(SR,10),fill=(40,55,58))
    d.text((x+488,y),src,font=F(SB,9),fill=MUT,anchor="ra")

# ---------- date check + legend ----------
dy=918
rrect([8,dy,1016,dy+48],7,(120,18,16))
text(16,dy+4,"DATE CHECK — NOT TODAY'S NEWS, EXCLUDED OR LABELLED ABOVE",F(SB,11),(255,220,180))
para(16,dy+19,"Nobel chair decision Wed (Trump reacted Thu) · CAF / UAE-Sudan / Beirut protests Wed · Nepal flood 26 Aug (Thu = legal declaration) · "
              "India lower-house vote 1 Dec · Wed market close is not Thu's · Mauritania 224 = missing estimate, unconfirmed · Kim arrival home, Trump signing, "
              "Huang verdict and Clipper flyby had NOT happened at cut-off.",
     F(SR,10.5 if False else 11),984,(255,240,230),lh=13,maxlines=3)
ly2=970
d.rectangle([8,ly2,1016,ly2+48],fill=DEEP)
text(16,ly2+4,"HOW SURE ARE WE?",F(SB,11),AMBER)
legs=[("CONFIRMED","2+ credible sources"),("OFFICIAL","authority's own statement"),
      ("REPORTED","attributed claim"),("FORECAST","scheduled, not yet happened")]
for i,(t,dfn) in enumerate(legs):
    x=16+i*250; pill(x,ly2+20,t,TEAL)
    para(x+tw(t,F(SB,9))+22,ly2+19,dfn,F(SR,10),150,SKY,lh=11,maxlines=2)
text(1008,ly2+4,"Cut-off ~15:45 UTC · scenes drawn",F(SR,10),SKY,anchor="ra")

img.save(os.path.join(BASE,"entry.png"),optimize=True)
print("entry.png",os.path.getsize(os.path.join(BASE,"entry.png")),"bytes, date size",size)
