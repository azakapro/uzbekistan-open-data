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
B=[("Nest One",266.5,2023,"slant"),("Piramit\nTower",203,2024,"pyr"),("SQB",161,2023,"min"),("BoMI Finance\nCenter",144,2025,"flat"),("Aloqabank",140,2023,"step"),("Asakabank",136,2023,"cut"),("National\nBank",108,1997,"round")]
fig,ytop=poster("Tashkent is\ngrowing up","The six tallest buildings in the city are all new. In grey: the National Bank,\nthe tallest until 2023","TASHKENT   ·   SKYLINE")
ax,T,R=canvas(fig); base=455; top=ytop*H-175; S=(top-base)/266.5; x0,x1=75,1925; gap=40; bw=(x1-x0-gap*6)/7
ax.add_patch(plt.Rectangle((0,base-9),W,9,fc=INK,zorder=5,lw=0))
def body(kind,x,w,h):
    a,b=x,x+w; y=base; t=y+h; c=(a+b)/2
    if kind=="slant": return [(a,y),(a,t-170),(a+w*.30,t),(b,t-95),(b,y)]
    if kind=="pyr": return [(a,y),(a,t-150),(c,t),(b,t-150),(b,y)]
    if kind=="min": return [(a+w*.05,y),(a+w*.05,t-46),(a+w*.16,t-46),(a+w*.16,t),(b-w*.16,t),(b-w*.16,t-46),(b-w*.05,t-46),(b-w*.05,y)]
    if kind=="step": return [(a+w*.03,y),(a+w*.03,t-60),(a+w*.34,t-60),(a+w*.34,t),(b-w*.03,t),(b-w*.03,y)]
    if kind=="cut": return [(a+w*.10,y),(a,y+h*.45),(a+w*.14,t),(b-w*.14,t),(b,y+h*.45),(b-w*.10,y)]
    if kind=="round": th=np.linspace(math.pi,0,25); return [(a+w*.08,y)]+[(c+w*.42*math.cos(q),t-60+60*math.sin(q)) for q in th]+[(b-w*.08,y)]
    return [(a+w*.04,y),(a+w*.04,t),(b-w*.04,t),(b-w*.04,y)]
for i,(n,h,yr,k) in enumerate(B):
    x=x0+i*(bw+gap); hh=h*S; old=yr<2000; c="#9097A6" if old else ORANGE if i==0 else BLUE
    V=body(k,x,bw,hh); P=Polygon(V,closed=True,fc=c,ec='none',zorder=3); ax.add_patch(P); assert abs(max(v[1] for v in V)-base-hh)<1e-6
    yy=base+34
    while yy<base+hh-52:
        for q in (.17,.35,.53,.71):
            w=plt.Rectangle((x+bw*q,yy),bw*.10,22,fc='white',alpha=.34,zorder=4,lw=0); ax.add_patch(w); w.set_clip_path(P)
        yy+=52
    T(x+bw/2+(18 if i==0 else 0),base+hh+(52 if i else 50),f"{h:g} m",19 if i else 20.5,fontweight='bold',ha='center',color=c if not old else TEXT)
    ls=n.split('\n')
    for j,l in enumerate(ls): T(x+bw/2,base-52-j*46,l,12.2,fontweight='bold',ha='center')
    T(x+bw/2,base-52-len(ls)*46-2,str(yr),12,ha='center',color=TEXT)
done(fig,"240_Tashkent_Skyline","Heights: Council on Vertical Urbanism (Nest One, National Bank), Bir Insaat (Piramit Tower), SQB, UzDaily (BoMI), Arcplus (the other two).\nYears: Wikipedia. The shapes are simplified. The TV Tower, 375 m, is not a building and is left out.")
