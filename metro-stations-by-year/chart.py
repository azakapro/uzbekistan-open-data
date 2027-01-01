import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
import json, math, csv, numpy as np
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Circle, Polygon, Ellipse
import matplotlib.patheffects as pe
ORANGE="#E2761B"; RED="#C22F3D"; GREEN="#1E9E6A"; DARK="#171B24"; AMBER="#E9A21F"; PINK="#B5348B"; PURPLE="#6B46C1"
W,H=2000,2500
def canvas(fig):
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off'); ax.set_autoscale_on(False)
    def T(x,y,t,fs,**k):
        k.setdefault('color',INK); return ax.text(x,y-0.727*fs*250/72/2,t,fontsize=fs,va='baseline',**k)
    def R(x,y,w,h,c,r=0,z=2,**k):
        ec=k.pop('ec','none')
        p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=c,ec=ec,zorder=z,**k) if r else plt.Rectangle((x,y),w,h,fc=c,ec=ec,zorder=z,**k)
        ax.add_patch(p); return p
    return ax,T,R
def width(fig,t):  # text width in data px (canvas axes)
    b=t.get_window_extent(fig.canvas.get_renderer()); return b.width
def done(fig,name,note):
    footer(fig,note); fig.savefig("image.png",facecolor=BG); plt.close(fig); print('saved',name)
def topo(path="countries-50m.json"):
    t=json.load(open(path)); sx,sy=t['transform']['scale']; tx,ty=t['transform']['translate']; arcs=[]
    for a in t['arcs']:
        x=y=0; o=[]
        for dx,dy in a: x+=dx; y+=dy; o.append((x*sx+tx,y*sy+ty))
        arcs.append(o)
    ring=lambda idx:[p for j,i in enumerate(idx) for p in (arcs[i] if i>=0 else arcs[~i][::-1])[0 if j==0 else 1:]]
    out={}
    for g in t['objects']['countries']['geometries']:
        polys=[g['arcs']] if g['type']=='Polygon' else g['arcs'] if g['type']=='MultiPolygon' else []
        out[g['properties']['name']]=[[ring(r) for r in p] for p in polys]
    return out
import csv
ST={}
for r in csv.DictReader(open('../tashkent-metro-reach/metro_stations.csv')): ST[r['station']]=(float(r['lon']),float(r['lat']))
LN={'C':["Buyuk Ipak Yo'li","Pushkin","Hamid Olimjon","Amir Temur xiyoboni","Mustaqillik maydoni","Paxtakor","Xalqlar do'stligi","Milliy bog'","Novza","Mirzo Ulug'bek","Chilonzor","Olmazor","Choshtepa","O'zgarish","Sergeli","Yangihayot","Chinor"],
'U':["Beruniy","Tinchlik","Chorsu","G'afur G'ulom","Alisher Navoiy","O'zbekiston","Kosmonavtlar","Oybek","Toshkent","Mashinasozlar","Do'stlik"],
'Y':["Turkiston","Yunusobod","Shahriston","Bodomzor","Minor","Abdulla Qodiriy","Yunus Rajabiy","Ming O'rik"],
'R':["Texnopark","Yashnobod","Tuzel","Olmos","Rohat","Yangiobod","Qo'yliq","Matonat","Qiyot","Tolariq","Xonobod","Quruvchilar","Turon","Qipchoq"]}
OP={}
def o(y,*n):
    for s in n: assert s in ST and s not in OP,s; OP[s]=y
o(1977,"Amir Temur xiyoboni","Mustaqillik maydoni","Paxtakor","Xalqlar do'stligi","Milliy bog'","Novza","Mirzo Ulug'bek","Chilonzor","Olmazor")
o(1980,"Buyuk Ipak Yo'li","Pushkin","Hamid Olimjon"); o(1984,"Alisher Navoiy","O'zbekiston","Kosmonavtlar","Oybek","Toshkent"); o(1987,"Mashinasozlar","Do'stlik"); o(1989,"Chorsu","G'afur G'ulom"); o(1991,"Beruniy","Tinchlik")
o(2001,"Shahriston","Bodomzor","Minor","Abdulla Qodiriy","Yunus Rajabiy","Ming O'rik"); o(2020,"Choshtepa","O'zgarish","Sergeli","Yangihayot","Chinor","Turkiston","Yunusobod",*LN['R'][:7]); o(2023,*LN['R'][7:12]); o(2024,*LN['R'][12:])
assert len(OP)==50==len(ST)==sum(len(v) for v in LN.values())

OLD,NEW="#2F6FD6",ORANGE
n_old=sum(v<=2001 for v in OP.values()); n_new=sum(v>=2020 for v in OP.values()); assert (n_old,n_new)==(29,21)
kx=math.cos(math.radians(41.3))
fig,ytop=poster("4 in 10 metro\nstations are new","All 50 stations of the Tashkent metro. The orange ones opened since 2020","TASHKENT   ·   METRO")
ax,T,R=canvas(fig)
xs=[a[0] for a in ST.values()]; ys=[a[1] for a in ST.values()]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
top=ytop*H-95; bot=590; S=min(1560/((x1-x0)*kx),(top-bot)/(y1-y0)); cx=960
X=lambda lo:cx+(lo-(x0+x1)/2)*kx*S; Y=lambda la:bot+(la-y0)*S
for L in LN.values():
    for a,b in zip(L,L[1:]):
        new=max(OP[a],OP[b])>=2020
        ax.plot([X(ST[a][0]),X(ST[b][0])],[Y(ST[a][1]),Y(ST[b][1])],color=NEW if new else OLD,lw=8.5,zorder=3 if new else 4,solid_capstyle='round')
for s,(lo,la) in ST.items():
    c=NEW if OP[s]>=2020 else OLD; ax.add_patch(Circle((X(lo),Y(la)),19,fc='white',ec=c,lw=4.6,zorder=6))
LB={"Turkiston":(44,0,'left'),"Yunusobod":(44,0,'left'),"Beruniy":(-44,0,'right'),"Buyuk Ipak Yo'li":(44,0,'left'),"Chilonzor":(-44,8,'right'),"Chorsu":(-58,-60,'center'),"Do'stlik":(-10,-66,'center'),"Qo'yliq":(30,-50,'left'),"Chinor":(-52,-4,'right'),"Texnopark":(-50,-66,'left'),"Toshkent":(0,-62,'center')}
for s,(dx,dy,ha) in LB.items():
    if s in ("Do'stlik",): continue
    T(X(ST[s][0])+dx,Y(ST[s][1])+dy,s,13,ha=ha,color=INK,zorder=8)
for x,c,n,t in ((120,OLD,n_old,"stations opened\nin 1977–2001"),(1060,NEW,n_new,"stations opened\nin 2020–2024")):
    b=T(x,350,str(n),54,fontweight='bold',color=c); w=width(fig,b)
    a,d=t.split('\n'); T(x+w+36,386,a,15.5,color=INK); T(x+w+36,318,d,15.5,color=INK)
done(fig,"244_Metro_New_Stations","Opening dates: Wikipedia. The totals, 29 stations in 2016 and 50 now, match Kun.uz, 5 November 2026. Positions: OpenStreetMap.\nLines are drawn as straight links between stations.")
