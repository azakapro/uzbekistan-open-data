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
N=1411; S=915
APP=[("Telegram",.861,"#2AA1DA"),("Instagram",.927*S/N,"#C2357F"),("Facebook",.282*S/N,"#2F6FD6"),("TikTok",.142*S/N,DARK)]
for n,v,c in APP: print(n,round(v*100,1),round(v*10))
fig,ytop=poster("9 in 10 adults\nare on Telegram","Out of 10 adults in Uzbekistan, how many use each app","UZBEKISTAN   ·   APPS")
ax,T,R=canvas(fig); top=ytop*H-40; bot=235; rh=(top-bot)/4; GREY="#DDD8CA"
def person(x,y,h,c):
    ax.add_patch(Circle((x,y+h*.80),h*.175,fc=c,ec='none',zorder=3))
    w=h*.52; b=h*.56; r=w*.46
    p=Path([(x-w/2,y),(x-w/2,y+b-r),(x-w/2,y+b),(x-w/2+r,y+b),(x+w/2-r,y+b),(x+w/2,y+b),(x+w/2,y+b-r),(x+w/2,y),(x-w/2,y)],[1,2,3,3,2,3,3,2,79]); ax.add_patch(PathPatch(p,fc=c,ec='none',zorder=3))
for i,(n,v,c) in enumerate(APP):
    y=top-rh*(i+1); k=round(v*10); T(120,y+rh-72,n,20,fontweight='bold',color=INK)
    for j in range(10): person(177+j*130,y+52,218,c if j<k else GREY)
    T(1500,y+190,f"{k} in 10",33,fontweight='bold',color=c); T(1503,y+98,f"{v*100:.0f}% of adults",14,color=TEXT)
done(fig,"188_Apps_Uzbekistan","Source: National Study of Media Consumption in Uzbekistan, 1,411 adults interviewed at home, 8–19 September 2026. Instagram, Facebook\nand TikTok are calculated from users of social networks. YouTube is left out: few people named it as a social network.")
