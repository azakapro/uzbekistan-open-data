import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import csv, math
import json
D=json.load(open('../tashkent-metro-reach/data.json'))['polys']  # district borders, OpenStreetMap
import matplotlib.patheffects as pe
R=list(csv.DictReader(open("tashkent_coding_schools.csv")))
GREEN="#1E9E6A"; ORANGE="#E2761B"; TINT="#EAE6DB"
KIDS={'MARS IT School','CoddyCamp'}
def col(s): return BLUE if s in KIDS else GREEN if s=='School 21' else ORANGE
n=[sum(1 for r in R if col(r['school'])==c) for c in (BLUE,ORANGE,GREEN)]
assert len(R)==23 and n==[12,10,1] and len({r['school'] for r in R})==11
fig,ytop=poster("Where Tashkent\nlearns to code","23 branches of 11 IT schools, December 2026","TASHKENT   ·   CODING SCHOOLS")
kx=math.cos(math.radians(41.3))
ax=fig.add_axes([0.02,0.185,0.96,ytop-0.012-0.185]); ax.axis('off'); ax.set_aspect('equal')
for k,v in D.items(): ax.fill([x*kx for x,y in v],[y for x,y in v],fc=TINT,ec="white",lw=2.2,zorder=1)
# label offsets in units of 0.001 degree: (school, branch): (dx, dy, ha)
L={('MARS IT School','Tinchlik'):(-3.6,0,'right','MARS'),('MARS IT School','Yunusabad'):(-3.6,0,'right','MARS'),
('MARS IT School','Chilanzar'):(3.6,1.6,'left','MARS'),('MARS IT School','Buyuk Ipak Yuli'):(-3.6,0,'right','MARS'),
('MARS IT School','Sergeli'):(3.6,0,'left','MARS'),('MARS IT School','Minor'):(0,-5.9,'center','MARS'),
('CoddyCamp','Yashnobod'):(3.6,0,'left','CoddyCamp'),('CoddyCamp','Yunusobod'):(0,6.1,'center','CoddyCamp'),
('CoddyCamp','Sergeli'):(0,-5.9,'center','CoddyCamp'),('CoddyCamp','Buyuk Ipak Yoli'):(3.6,0,'left','CoddyCamp'),
('CoddyCamp','Novza'):(-3.6,0,'right','CoddyCamp'),('CoddyCamp','Ganga'):(0,6.1,'center','CoddyCamp'),
("Najot Ta'lim",'Chilonzor'):(-3.6,-0.8,'right',"Najot Ta'lim"),("Najot Ta'lim",'Xadra'):(-8,-5.5,'center',"Najot Ta'lim"),
('PROWEB','Aybek 1'):(0,-13,'center','PROWEB (2)'),('PDP Academy',''):(-3.6,0,'right','PDP Academy'),
('IT STEP Academy',''):(0,5.3,'center','IT STEP'),('Cyber Science',''):(9.6,-9.8,'left','Cyber Science'),
('Fintech Hub',''):(-3.6,0,'right','Fintech Hub'),('Faraday',''):(1,5.3,'center','Faraday'),
('BePro IT Academy',''):(3.6,0,'left','BePro'),('School 21',''):(4.2,0,'left','School 21')}
for r in R:
    x,y=float(r['lon'])*kx,float(r['lat']); c=col(r['school'])
    ax.scatter([x],[y],s=95 if c!=GREEN else 170,c=c,ec='white',lw=1.2,zorder=8)
    k=(r['school'],r['branch'])
    if k in L:
        dx,dy,ha,t=L[k]
        if t=='PROWEB (2)': ax.plot([x,x],[y,y-.0105],color=INK,lw=1,zorder=4)
        if t=='Cyber Science': ax.plot([x,x+(dx-.5)/1000],[y,y+dy/1000],color=INK,lw=1,zorder=4)
        ax.text(x+dx/1000,y+dy/1000,t,ha=ha,va='center',fontsize=12,fontweight='bold',color=INK,zorder=7,path_effects=[pe.withStroke(linewidth=3.4,foreground=TINT)])
ax.set_xlim(69.117800*kx,69.481100*kx); ax.set_ylim(41.1605,41.4015)
for x,k,c,t in ((0.06,0,BLUE,"only for children\nand teens"),(0.40,1,ORANGE,"for adults, or\nfor all ages"),(0.74,2,GREEN,"free of charge,\nfrom age 18")):
    fig.text(x,0.155,str(n[k]),fontsize=27,fontweight='bold',color=c,va='center')
    fig.text(x+(0.078 if n[k]>9 else 0.045),0.155,t,fontsize=12.5,color=INK,va='center',linespacing=1.35)
footer(fig,"Schools with classrooms and an address confirmed on their own site or in Spot.uz's price review of 14 Dec 2026; not a full list.\n"
 "Positions: MARS IT School's site; OpenStreetMap. Two CoddyCamp dots (Yunusabad, Sergeli) are approximate.")
fig.savefig("image.png",facecolor=BG)
