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
fig,ytop=poster("29 of 100 schools,\n9 of 100 pupils","Private schools in Tashkent and the pupils they teach, 2025/26","TASHKENT   ·   SCHOOLS")
ax,T,R=canvas(fig); print(145/503,50324/562053,(562053-50324)/(503-145),50324/145)
def school(x,y,s,c): 
    ax.add_patch(Polygon([(x-s*.46,y+s*.10),(x,y+s*.48),(x+s*.46,y+s*.10)],closed=True,fc=c,zorder=3)); R(x-s*.38,y-s*.42,s*.76,s*.54,c,0,3)
    R(x-s*.09,y-s*.42,s*.18,s*.28,BG,0,4); 
    for k in(-.27,.15): R(x+s*k,y-s*.10,s*.12,s*.12,BG,0,4)
def kid(x,y,s,c): ax.add_patch(Circle((x,y+s*.25),s*.19,fc=c,zorder=3)); ax.add_patch(FancyBboxPatch((x-s*.26,y-s*.44),s*.52,s*.44,boxstyle=f"round,pad=0,rounding_size={s*.2}",fc=c,ec='none',zorder=3))
side=880; RH=124; y1=ytop*H-55; off="#D5D0C4"
for k,(x0,fn,n,big,sm) in enumerate(((90,school,29,"145 of 503","schools are private"),(1030,kid,9,"50,324 of 562,053","pupils go there"))):
    c=side/10
    for i in range(100):
        r,q=divmod(i,10); fn(x0+c*(q+.5),y1-RH*10+RH*(r+.5),(92 if fn is school else 104),BLUE if i<n else off)
    T(x0+side/2,y1-RH*10-76,big,27 if k==0 else 25,fontweight='bold',color=BLUE,ha='center'); T(x0+side/2,y1-RH*10-158,sm,15,ha='center',color=TEXT)
T(1000,338,"Average school: 347 pupils if private, 1,429 if state",16.5,ha='center',color=INK,fontweight='bold')
done(fig,"242_Private_Schools_Tashkent","One picture = 1 of every 100 schools or pupils. Tashkent city, start of the 2025/26 school year.\nSource: National Statistics Committee of Uzbekistan (siat.stat.uz).")
