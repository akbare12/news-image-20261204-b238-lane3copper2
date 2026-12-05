from PIL import Image, ImageDraw, ImageFont
import os, textwrap
W=H=1024
BG=(247,234,217); INK=(26,18,11); COP=(184,115,51); DCOP=(122,63,22)
CREAM=(255,248,235); TEAL=(18,92,92); RED=(168,32,32); GOLD=(232,176,75)
DARK=(32,20,14); GREY=(92,74,58); WHITE=(255,255,255)
img=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s):
    try: return ImageFont.truetype(FD+n,s)
    except: return ImageFont.load_default()
def fb(s): return F('DejaVuSans-Bold.ttf',s)
def fr(s): return F('DejaVuSans.ttf',s)
def fs(s): return F('DejaVuSerif-Bold.ttf',s)
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=''
    for w in words:
        x=(cur+' '+w).strip()
        if d.textlength(x,font=font)<=mw: cur=x
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def txt(x,y,t,font,fill=INK,mw=900,lh=None,maxl=99,align='l'):
    lh=lh or int(font.size*1.18)
    lines=wrap(t,font,mw)[:maxl]
    for i,ln in enumerate(lines):
        xx=x
        if align=='c': xx=x+(mw-d.textlength(ln,font=font))/2
        if align=='r': xx=x+mw-d.textlength(ln,font=font)
        d.text((xx,y+i*lh),ln,font=font,fill=fill)
    return y+len(lines)*lh
def box(x,y,x2,y2,fill,outline=None,width=1):
    d.rectangle([x,y,x2,y2],fill=fill,outline=outline,width=width)
# ticker top
box(0,0,1024,26,DARK)
txt(8,5,'FRI 4 DEC 2026 +++ PAPUA 64 +++ HORMUZ CLAIM UNVERIFIED +++ US PAYROLLS -6,000 +++ RBI 6.00% +++ BTC $50,000',fb(13),GOLD,1008,16,1)
# map left top
box(8,32,264,172,(214,232,224),TEAL,2)
txt(14,36,'WORLD MAP · 13 LEAD PINS',fb(12),TEAL,244,15,1)
# stylised continents
for pts in [[(18,78),(58,62),(92,70),(84,96),(52,104),(30,96)],[(62,108),(86,104),(92,132),(74,158),(60,132)],[(118,66),(150,58),(168,76),(148,92),(122,88)],[(126,96),(158,94),(166,128),(142,156),(124,126)],[(168,62),(226,58),(248,82),(220,104),(182,96),(166,80)],[(196,112),(232,108),(246,132),(218,148),(198,134)],[(228,140),(254,138),(256,158),(232,160)]]:
    d.polygon(pts,fill=(150,190,160),outline=TEAL)
pins=[(242,146),(158,66),(146,72),(150,88),(166,92),(138,64),(48,80),(190,104),(70,88),(34,84),(226,82),(232,78),(158,100)]
for i,(x,y) in enumerate(pins,1):
    d.ellipse([x-8,y-8,x+8,y+8],fill=RED if i==5 else COP,outline=WHITE,width=1)
    s=str(i); d.text((x-d.textlength(s,font=fb(9))/2,y-6),s,font=fb(9),fill=WHITE)
txt(14,158,'Pins = lead stories 1-13',fr(10),GREY,244,12,1)
# masthead copper centre top
box(272,32,752,172,COP,DCOP,3)
txt(282,40,'THE COPPER WIRE',fs(40),WHITE,460,46,1,'c')
txt(282,88,'FRIDAY 4 DECEMBER 2026',fb(30),DARK,460,36,1,'c')
txt(282,128,'41 verified stories · 13 leads · ALSO 14-41 · English edition',fb(14),WHITE,460,18,1,'c')
txt(282,148,'Facts as reported Friday; earlier events dated',fr(12),CREAM,460,15,1,'c')
# right top edition box
box(760,32,1016,172,DARK,COP,2)
txt(768,38,'AT A GLANCE',fb(16),GOLD,240,20,1)
for i,s in enumerate(['64  Papua toll','-6,000  US payrolls','6.00%  RBI repo','$50k  Bitcoin test']):
    txt(768,62+i*22,s,fb(16),WHITE,240,20,1)
txt(768,150,'CLAIM flagged in red',fb(12),GOLD,240,15,1)
# hero right middle (story 1)
box(668,180,1016,624,DARK,COP,3)
txt(678,188,'1 · INDONESIA · PAPUA · OFFICIAL',fb(13),GOLD,328,16,1)
txt(678,206,'PAPUA TOLL\nRISES TO 64',fs(34),WHITE,328,40,2)
# hero scene: copper mountains, sun, houses
box(678,290,1006,420,(250,214,160))
d.ellipse([920,302,972,354],fill=GOLD,outline=COP,width=3)
d.polygon([(678,420),(770,322),(850,420)],fill=(96,64,40))
d.polygon([(790,420),(888,306),(1006,420)],fill=(70,88,62))
d.polygon([(678,420),(760,362),(900,420)],fill=(122,63,22))
for hx in (706,764,828,896,948):
    box(hx,388,hx+34,418,CREAM,INK,1); d.polygon([(hx-3,388),(hx+17,372),(hx+37,388)],fill=RED)
txt(678,428,'Police said Friday 62 people died in Papua plus 2 in Kendari — 64 across the unrest; 69 injured and 11,111 displaced. Wamena recorded 39 deaths.',fr(16),WHITE,328,21,5)
txt(678,540,'Main unrest was 1-2 Dec: not all deaths occurred Friday.',fb(15),GOLD,328,20,3)
txt(678,596,'Reuters · AP',fb(13),CREAM,328,16,1)
# 12 lead cards grid left-middle (stories 2-13)
cards=[
('2 · RUSSIA · NUCLEAR','5 dead at Sarov arms centre','Thu-night blast in conventional ammo unit, disclosed Fri. Radiation normal; no public threat. OFFICIAL · Reuters/AP'),
('3 · UKRAINE · WAR','Kyiv hits explosives plant','Ukraine says it struck Sverdlov plant, Dzerzhinsk, overnight to Fri; 2 industrial sites drone-damaged. Reuters/Ukraine GS'),
('4 · GAZA · AID','Camps called "disaster zones"','Winter committee Fri urged move to higher ground. 22,500 tents flooded/damaged (Thu figure). Anadolu/ANTARA'),
('5 · IRAN · HORMUZ · CLAIM','CLAIM: 3 tankers hit mines','IRGC claims 3 tankers burned overnight, 2 N of Khasab, 1 near Musandam. Not independently verified. AP/Arab News'),
('6 · RUSSIA · UK/FRANCE','Transcript row escalates','UK envoy Casey in Moscow Fri called Burnham-Macron transcript fake; Paris summoned Russian official. Reuters/AP'),
('7 · UNITED STATES · JOBS','Payrolls fall 6,000 in Nov','Far below +90,000 forecast; jobless 4.1% to 4.0% as workforce shrank. Oct revised +144,000. Reuters/BLS'),
('8 · INDIA · RATES','RBI hikes repo to 6.00%','Fri +50bp from 5.50%, MPC vote 5-1. Oct retail inflation 6.09%, above 6% cap. RBI/Reuters'),
('9 · MARKETS · CRYPTO','Bitcoin tests $50,000','Fri snapshot near $51,100, lowest since Aug 2024; US spot ETFs lost $715.6m Thu. CoinDesk/Reuters'),
('10 · TECH · OPENAI','OpenAI revenue ~$50bn','WSJ Fri: annualised to Nov, flat ~2 months, ~20% below Q4 target; Nvidia ~-4% early. WSJ/Investopedia'),
('11 · SOUTH KOREA · COURTS','Yoon term cut 30 to 23 years','Seoul appeals court Fri, N Korea drone / martial-law pretext case. Kim 23 yrs, Yeo 10. Reuters/Yonhap'),
('12 · NORTH KOREA · SUB','Nuclear sub exterior near done','S Korean intel Fri: 8,700-ton boat in final build stage; reactor and launch unclear. Reuters/Yonhap'),
('13 · SAUDI · HOUTHI','Saudi intercepts Houthi missile','Cruise missile toward Riyadh region stopped Fri, 2nd straight night. Al Jazeera/Gulf News-SPA'),
]
for idx,(kick,head,body) in enumerate(cards):
    col=idx%3; row=idx//3; x=8+col*220; y=180+row*112
    fill=(255,244,226) if idx%2==0 else (238,226,205)
    if idx==3: fill=(255,226,220)
    box(x,y,x+212,y+108,fill,RED if idx==3 else COP,2 if idx==3 else 1)
    box(x,y,x+212,y+19,RED if idx==3 else DCOP)
    txt(x+6,y+2,kick,fb(11),WHITE,200,14,1)
    yy=txt(x+6,y+21,head,fb(15),INK,200,17,2)
    txt(x+6,yy+1,body,fr(11),INK,200,12,4)
# ALSO 14-41 bottom, 4 columns x 7 rows
also=[
'14 OECD lifts world growth to 3.2% in 2026, 3.3% 2027-28 Fri — OECD/Reuters',
'15 EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs Fri — Reuters/MLex',
'16 Mercosur leaders meet Montevideo Fri amid Milei-Lula tension — Reuters/CNA',
'17 Abby Choi ex-husband + 2 ex-in-laws guilty Fri, life jail in HK — AP/BBC',
'18 Ethiopia parliament Fri: amended constitution effective 8 Dec — Abay Times/Fana',
'19 France/UK lead Paris talks Fri, ~40 nations, Russia shadow fleet — Reuters/Le Monde',
'20 Estonia FM Fri: would close Baltic to Russia if EU/NATO attacked — RND/DW',
'21 Kyiv mayor Fri mourning day; power sometimes 700 of 1,600 MW — Reuters/SRN',
'22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi — SANA/MEE',
'23 Trump Fri: Putin not expected at Florida G20 14-15 Dec — AP/NY Post',
'24 Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m — Reuters/AP',
'25 Japan weighs 70tn yen ($439bn) 5-yr defence budget vs 43tn plan — Reuters',
'26 France Fri to back EU authorisation of Tesla assisted driving — Reuters',
'27 Six EU public banks plan at least 500m euro defence funds, 2027 — Reuters/Euronext',
'28 Tesla starts assisted-driving upgrades in China Fri — Reuters/CarNewsChina',
'29 Kioxia files US listing draft; buyback up to 25% for 2.2tn yen Fri — Reuters',
'30 AirAsia Fri: RM2-RM15 carbon surcharge, intl, from 15 Jan — Reuters/AFP',
'31 Sensex closes Fri +429.57 (0.52%) at 83,796.94; Nifty 25,698.90 — HBL',
'32 Europe shares open lower Fri; STOXX 600 -0.25% to 654.91, 08:00 GMT — Reuters',
'33 Brent ~$93, gold ~$3,735/oz Fri snapshot amid US-Iran tension — Moneycontrol',
'34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254 — BBC/F1i',
'35 Real Madrid Fri extends captain Valverde to 30 June 2031 — Real Madrid/Reuters',
'36 Andhra chase 204/5, beat Punjab 203/8; first SMAT final Fri — IANS',
'37 BCCI Fri: KL Rahul replaces Iyer as India ODI vice-captain — Reuters/ESPNcricinfo',
'38 Capt Amarinder Singh quits BJP, rejoins Congress Fri after 5 yrs — HBL',
'39 Esther Wanja Muthoni back in Kenya Fri with baby; sentence quashed 28 Nov — People Daily',
'40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is, 10km deep — USGS',
'41 Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; final Sun — Hollywoodbets',
]
box(8,632,1016,924,CREAM,COP,2)
box(8,632,1016,656,TEAL)
txt(14,636,'ALSO TODAY · 14-41 · ONE-LINE BRIEFS WITH SOURCES',fb(15),WHITE,990,18,1)
for i,s in enumerate(also):
    col=i//7; row=i%7; x=14+col*252; y=662+row*37
    if row: d.line([x,y-3,x+240,y-3],fill=(214,190,160),width=1)
    txt(x,y,s,fr(11),INK,240,13,3)
# number strip bottom left
box(8,932,700,1016,COP,DCOP,2)
txt(14,938,'NUMBERS STRIP',fb(13),WHITE,674,16,1)
txt(14,958,'64 Papua toll  ·  -6,000 US payrolls  ·  6.00% RBI repo',fb(19),DARK,674,24,1)
txt(14,986,'$50k BTC test  ·  8,700t N Korea sub  ·  41 stories',fb(19),WHITE,674,24,1)
# DATE CHECK right bottom, separate
box(708,932,1016,1016,(255,226,220),RED,3)
txt(714,936,'DATE CHECK — NOT FRIDAY NEWS',fb(13),RED,296,16,1)
txt(714,954,'Hormuz 1-tanker claim Thu; Gaza tents Thu, child Wed; Houthi debris injuries Thu; Sarov blast Thu night, disclosed Fri.',fr(11),INK,296,14,4)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out)
print(out,img.size)
