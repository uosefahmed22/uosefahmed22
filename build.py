"""Build the profile's animated SVGs with Python 3.10+ (no dependencies)."""
from pathlib import Path
from random import Random
from html import escape

out = Path(__file__).resolve().parent / "assets"
rng = Random(42)
ink, navy, violet, pink, cyan, white = "#090a22", "#161638", "#a28aff", "#ff70bf", "#52f5ee", "#f4f5ff"

def box(x,y,w,h,c,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'

def label(x,y,s,size=20,c=white,extra=""):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" {extra}>{escape(s)}</text>'

def group(s,attrs):
    return f'<g {attrs}>{s}</g>'

def motion(s,name,time,delay=0,curve="linear"):
    return group(s,f'style="animation:{name} {time}s {curve} {delay}s infinite"')

def gradient(key,colors,horizontal=False):
    axis='x2="1" y2="0"' if horizontal else 'x2="0" y2="1"'
    stops=''.join(f'<stop offset="{i/(len(colors)-1):.2f}" stop-color="{c}"/>' for i,c in enumerate(colors))
    return f'<linearGradient id="{key}" {axis}>{stops}</linearGradient>'

def save(name,h,s,css="",defs="",w=960):
    svg=f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Consolas, Liberation Mono, monospace" font-weight="bold">
<defs>{gradient('dark',[ink,'#211946',ink],True)}{defs}</defs>
<style>
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.28}}}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
@keyframes tap{{50%{{transform:translateY(1px)}}}}
@keyframes blink{{50%{{opacity:0}}}}
{css}
@media(prefers-reduced-motion:reduce){{g,rect,text{{animation:none!important}}}}
</style>
{box(0,0,w,h,'url(#dark)')}{s}
</svg>"""
    (out/f"{name}.svg").write_text(svg,encoding="utf8")

def sparkle(x,y,c):
    return motion(box(x-1,y-4,2,8,c)+box(x-4,y-1,8,2,c),"pulse",rng.choice([2,3,4]),-round(rng.random()*3,2))

def sprite(x,y,rows,palette,scale=1):
    art=""
    for j,row in enumerate(rows.split()):
        for i,k in enumerate(row):
            if k in palette:
                art+=box(i,j,1,1,palette[k])
    return group(art,f'shape-rendering="crispEdges" transform="translate({x} {y}) scale({scale})"')

# Night shift. One scene pixel occupies three display pixels.
sky=box(0,0,320,120,'url(#sky)')
for _ in range(120):
    x,y=rng.randrange(320),rng.randrange(60)
    sky+=motion(box(x,y,1,1,rng.choice([pink,white,violet])),'pulse',rng.choice([2,4,5]),-x%4-4)
sky+=motion(''.join(box(306+i*2,3-i,2,1,white,f'opacity="{1-i/14:.2f}"') for i in range(14)),'meteor',6)
sun='<circle cx="257" cy="36" r="24" fill="url(#sun)"/>'
for y in range(36,60,4):
    sun+=box(231,y,52,1+(y-36)//10,"#984498")
sky+=group(sun,'clip-path="url(#disc)"')
for layer in range(3):
    x=0
    while x<320:
        w=rng.randint(6,15)
        y=rng.randint(34,55)+layer*9
        c=['#713488','#392168','#161537'][layer]
        sky+=box(x,y,w,100-y,c)
        if rng.random()<.45:
            sky+=box(x+2,y-3,w-4,3,c)+box(x+3,y-10,1,9,c)+motion(box(x+3,y-11,1,1,pink),'blink',2)
        for a in range(x+1,x+w-1,3):
            for b in range(y+2,82,4):
                if rng.random()<.34:
                    sky+=box(a,b,1,2,rng.choice([pink,violet,'#6350bb','#ffbb81']))
        x+=w
train=box(0,0,114,5,'#7442bc')+box(0,0,114,1,pink)+box(112,2,4,2,cyan)
for i in range(16):
    train+=box(2+i*7,1,4,2,'#ffa599')
sky+=box(0,34,320,2,'#46205f')+motion(group(train,'transform="translate(-120 29)"'),'ride',12)
sky+=box(0,83,320,37,ink)+box(0,0,320,3,ink)+box(207,0,4,84,navy)+box(296,0,5,84,navy)
sky+=box(0,0,320,90,"url(#shade)")
# Desk, screens and syntax highlighting
room=box(132,93,188,27,'#10102b')+box(132,93,188,2,pink)+box(132,96,188,3,'#592c75')
for x,y,w,h in [(157,49,49,34),(211,42,62,39)]:
    room+=box(x+w//2-2,y+h,5,10,'#422775')+box(x+w//2-9,91,18,2,violet)
    room+=box(x,y,w,h,ink)+box(x+2,y+2,w-4,h-5,'#1d1a45')+box(x+2,y+2,w-4,4,'#37306b')
    for j,c in enumerate([pink,'#ffca82',cyan]):
        room+=box(x+4+j*3,y+3,2,2,c)
    room+=box(x+3,y+7,5,h-11,'#141331')
    for j in range(7):
        xx=x+(38 if x==211 else 10)+(j%3)*2
        yy=y+8+j*3
        for k in range(3):
            length=rng.randrange(2,5) if x==211 else rng.randrange(3,9)
            room+=motion(box(xx,yy,length,1,[pink,cyan,violet,white][(j+k)%4]),'pulse',3,-j*.32)
            xx+=length+1
    room+=motion(box(x+12,y+29,2,2,cyan),'blink',.9,0,'steps(1)')
room+=label(252,76,'C#',8,cyan)
room+=box(176,90,33,2,'#8270b3')+box(175,92,37,1,cyan)
for i in range(8):
    room+=box(177+4*i,89,3,1,white)
# Coffee steam and sleeping cat
room+=box(149,84,8,8,'#c65fbc')+box(150,85,6,2,ink)+box(147,86,3,4,pink)
for i in range(3):
    room+=motion(box(151+i*2,81,1,3,white),'steam',2.4,-i*.8)
cat=sprite(280,81,"""
..p.....p............
..pp...pp............
..bbbbbbb...vvvvvv...
.vbbbbbbbvvvbbbbbbv..
.vbbbbbbbbbbbbbbbbbv.
.bccbbccbbbbbbbbbbbv.
.bbbppbbbbbbbbbbbbbv.
..bbbbbbbbbbbbbbbbpv.
..vvbbbbbbbbbbbbbpv..
...ccccbbbbbbbbvvv...
....bbbbbbbbbbbbb....
""",dict(p=pink,b="#493972",v=violet,c=cyan))
room+=motion(cat,'tap',3)+motion(label(284,80,'z',5,white),'steam',3)
# Hoodie, headphones and chair
head=sprite(209,43,"""
..............vvvvvvvvvv......
..........vvvvhhhhhhhhhhvv....
........vvhhhhhhhhhhhhhhhhv...
......vvhhhhbbbbbbbbbbbhhhhv..
.....vhhbbbbbbbbbbbbbbbbbbbhv.
....vhbbbbbbbbbbbbbbbbbbbbbbv.
...vhbbbbbbbbbbbbbbbbbbbbbbbhv
..vhbbbbbbbbbbbbbbbbbbbbbbbbhv
.vhbbbbbbbbbbbbbbbbbbbbbbbbbbv
.vbbbbbbbbbbbbbbbbbbbbbbbbbbbv
vbbbbbbbbbbbbbbbbbbbbbbbbbbbbv
vbbbbbbbbbbbbbcccccccbbbbbbbhv
.bbbbbbbbbbbbcchhhhhccbbbbbbhv
..bbbbbbbbbbcchhhhhhhccbbbbbv.
..bpprrbbbbcchhbbbbbhhccbbbhv.
..prrrrbbbcchhbbbbbbbhhccbbv..
..prrrrbbbcchhbbvvvbbhhccbbv..
..pcrrrbbbcchhbbvvvbbhhccbv...
..pcrrrrbbcchhbbvvvbbhhccbv...
.pprrrrrrbbcchhbbbbbhhccbv....
.prrrrrrrrbbcchhhhhhhccbbv....
..rrrrrrrrrbbcccccccccbbv.....
...rrrrrrrrrrrhhhhhhbbvv......
...prrrrrrrrrrrrrhhhhv........
....ppppprrrrrrrrrrhv.........
.........rrrrrrrrrrhv.........
.........hhhhhhhhhhhh.........
""",dict(v=violet,h='#30215c',b=ink,p='#ffbc96',r='#ae526d',c=cyan),1.35)
room+=motion(head,'tap',3,0,'steps(2)')
room+=motion(box(191,87,14,3,'#ffc49b')+box(197,85,8,2,'#ef896f'),'tap',.32,0,'steps(2)')
room+='<path d="M194 86H205V80H211V74H218V70H242V74H249V80H254V96H230V109H199V100H194Z" fill="#46378e" stroke="#ad84fc" stroke-width="2"/>'
room+='<path d="M197 95H209V89H216V82H225V87H219V98H210V101H197Z" fill="#271e5c"/>'
room+=box(216,83,41,37,ink)+box(221,78,32,5,ink)+box(219,83,35,37,'#211943')+box(223,80,28,4,'#211943')+box(254,85,2,35,violet)+box(219,88,2,32,'#7656ba')
room+=label(226,102,'</>',11,violet)
scene=group(sky+room,'transform="scale(3)" shape-rendering="crispEdges"')
scene+=box(0,0,518,360,'url(#fade)')
for x,y in [(51,89),(408,50),(421,230),(360,306),(27,264),(891,58),(507,86)]:
    scene+=sparkle(x,y,cyan)
scene+=label(43,55,'●  CAIRO, EGYPT',19,cyan)
scene+=label(40,137,'Youssef',78,'url(#title)','font-family="Arial, sans-serif" font-weight="900"')
scene+=label(40,214,'Ahmed',78,'url(#title)','font-family="Arial, sans-serif" font-weight="900"')
scene+=label(44,259,'.NET Backend Developer',27,white)
scene+=label(44,314,'>',24,pink)
scene+=group(label(70,314,'C# + ASP.NET Core + SQL',22,cyan),'clip-path="url(#typing)"')
scene+=motion(box(70,320,12,3,cyan),'cursor',6,0,'steps(23)')
save("night-shift",360,scene,"""
@keyframes ride{0%{transform:translateX(0)}65%,100%{transform:translateX(450px)}}
@keyframes meteor{0%{opacity:0}5%{opacity:1}25%,100%{opacity:0;transform:translate(-96px,48px)}}
@keyframes steam{from{opacity:0}35%{opacity:.9}to{opacity:0;transform:translate(2px,-10px)}}
@keyframes type{0%,10%{width:0}65%,95%{width:305px}100%{width:0}}
@keyframes cursor{0%,10%{transform:translateX(0)}65%,95%{transform:translateX(305px)}}
""",gradient('sky',['#191542','#6a36a7','#ed5ea0','#ffae79'])+gradient('sun',['#ffe4a2','#ff648b'])+'<linearGradient id="title" x2="1" y2="0"><stop stop-color="#e7e4ff"/><stop offset=".5" stop-color="#91f7ff"><animate attributeName="offset" values="0;1;0" dur="6s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="#cbb7ff"/></linearGradient>'+"""
<clipPath id="disc"><circle cx="257" cy="36" r="24"/></clipPath>
<linearGradient id="shade"><stop stop-color="#080a22"/><stop offset=".41" stop-color="#100e2b"/><stop offset=".67" stop-color="#121334" stop-opacity="0"/></linearGradient>
<linearGradient id="fade"><stop stop-color="#090a22"/><stop offset=".72" stop-color="#090a22" stop-opacity=".82"/><stop offset="1" stop-color="#090a22" stop-opacity="0"/></linearGradient>
<clipPath id="typing"><rect x="70" y="280" width="305" height="40" style="animation:type 6s steps(23) infinite"/></clipPath>""")

# Request trace and response
panel=box(0,0,960,4,'url(#line)')
panel+=label(32,44,'> GET /developer',23,cyan)
for i,line in enumerate(['{ "role": ".NET Backend Developer",','  "focus": "Healthcare APIs",','  "team": "KHABEER Group" }']):
    panel+=motion(label(32,85+i*30,line,20,[white,violet,pink][i]),'reveal',5,-.55*(2-i))
panel+=box(468,28,2,116,'#45326a')
panel+=label(512,43,'REQUEST',16,violet)+label(799,43,'RESPONSE',16,pink)
panel+=box(545,83,320,3,'#5a428f')
panel+=motion(box(545,80,13,9,cyan),'route',4)
for i,t in enumerate(['Client','API','SQL']):
    x=510+150*i
    panel+=box(x,62,94,46,navy,f'stroke="{[violet,pink,cyan][i]}" stroke-width="2" rx="6"')
    panel+=label(x+47,92,t,21,white,'text-anchor="middle"')
panel+=motion(label(665,144,'200 OK',22,cyan),'success',4)
line=gradient('line',[violet,pink,cyan],True)
save('terminal',170,panel,"""
@keyframes reveal{0%{opacity:.18;transform:translateX(-8px)}18%,100%{opacity:1}}
@keyframes route{0%,100%{transform:translateX(0)}50%{transform:translateX(315px);fill:#ff70bf}}
@keyframes success{0%,50%{opacity:.2}80%,100%{opacity:1}}
""",line)
timeline=box(129,58,695,3,'url(#line)')+motion(box(136,56,44,7,white),'progress',5)
for i,(title,year) in enumerate([('GazlVolunteer','2024'),('Burgandy Store','APR 2026'),('KHABEER Group','OCT 2026')]):
    x=140+i*340
    color=[violet,pink,cyan][i]
    timeline+=label(x,32,year,18,color,'text-anchor="middle"')
    timeline+=motion(box(x-14,45,28,28,color),'pulse',2,-i*.65)+box(x-8,51,16,16,ink)+box(x-4,55,8,8,white)
    timeline+=label(x,101,title,23,white,'text-anchor="middle"')
save("timeline",124,timeline,'@keyframes progress{0%{transform:translateX(0)}100%{transform:translateX(640px)}}',line)

# Project covers: apple, open book and dumbbell
icons=[
""".......w..ggg..
.......w.gg....
..cccc.w..ccc..
.ccccccccccccc.
ccccccccccccccc
ccwwccccccccccc
cwwcccccccccccc
cwwcccccccccccc
ccccccccccccccc
ccccccccccccccc
.ccccccccccccc.
.ccccccccccccc.
..ccccccccccc..
...ccc...ccc...""",
"""..wwww...wwww..
.wccccw.wccccw.
cwcccccwcccccwc
cwcccccwcccccwc
cwwwwccwccwwwwc
cwcccccwcccccwc
cwwwwccwccwwwwc
cwcccccwcccccwc
cwwwwccwccwwwwc
cwcccccwcccccwc
cwwwwccwccwwwwc
cccccwwwwwccccc
.......w.......""",
"""...cc.....cc...
.cccc.....cccc.
.cwcc.....ccwc.
ccwcc.....ccwcc
ccwccwwwwwccwcc
ccwcccccccccwcc
ccwcc.....ccwcc
.cwcc.....ccwc.
.cccc.....cccc.
...cc.....cc..."""]
for i,(slug,title,subtitle,c) in enumerate([
        ('tawazon','Tawazon','NUTRITION  /  FITNESS',cyan),
        ('zad','ZadElealm','EDUCATION  /  ASSESSMENTS',violet),
        ('gym','Gym Management API','MEMBERSHIPS  /  WORKOUTS',pink)]):
    art=box(0,0,6,122,c)+motion(sprite(36,25+i*4,icons[i],dict(w=white,g="#b5f08d",c=c),5),'float',2.4)
    art+=label(146,58,title,36,white)+label(148,91,subtitle,18,c)
    for j in range(22):
        n=rng.randrange(2,10)
        art+=motion(box(664+12*j,60-4*n,7,n*8,c),'bars',1.8,round(-j*.14,2))
    save(slug,122,art,'@keyframes bars{0%,100%{transform:translateY(0);opacity:.9}50%{transform:translateY(42px) scaleY(.3);opacity:.38}}')

tools=['C#','.NET','EF Core','SQL Server','xUnit','Docker','Git','Angular','Redis','SignalR']
strip=''
for i,t in enumerate(tools):
    x=i*169
    c=[cyan,violet,pink][i%3]
    strip+=box(x+4,15,157,54,navy,f'rx="9" stroke="{c}"')
    strip+=label(x+83,49,t,21,c,'text-anchor="middle"')
save('stack',84,motion(strip+group(strip,'transform="translate(1690 0)"'),'scroll',32),'@keyframes scroll{to{transform:translateX(-1690px)}}')
footer=''
for i in range(48):
    footer+=sparkle(rng.choice([rng.randrange(280),rng.randrange(680,960)]),rng.randrange(70),rng.choice([violet,pink,cyan]))
for layer,c in enumerate([violet,pink,cyan]):
    path='M-480 94 '+('q120 -70 240 0 t240 0 '*4)+'v130h-1920z'
    footer+=motion(f'<path d="{path}" stroke="{c}" stroke-width="3" fill="{ink}" fill-opacity=".55"/>','wave',7+layer*3)
footer+=label(480,52,'Thanks for stopping by!',27,white,'text-anchor="middle"')
save('footer',130,footer,'@keyframes wave{to{transform:translateX(480px)}}')
