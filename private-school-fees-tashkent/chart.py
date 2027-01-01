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
F=[("Global Elite",4.1),("Wisdom",4.4),("Intello",4.5),("Salam",4.5),("Wise School",4.5),("Evrika",4.6),("Lumos Mind",4.8),
("UK School",5.0),("Nshtein",5.0),("Vselennaya Znaniy",5.3),("Cool Kids",5.5),("Euroasia",6.0),("Humo",6.0),("Oriental School",6.0),("Rahimov School",6.5),("Vosiq",6.6),("Goldstars",6.9),("Mezon",6.9),("Smart School",6.9),
("Little Harvard",7.0),("Shkolnaya Akademiya",7.0),("Profi School",7.2),("Happy Time",7.8),("Sehriyo",7.9),("Wunderkind",8.4),("Bek School",8.5),("Diplomat",8.5),("Oxbridge",8.5),("Intellect",8.6),("New Tone",8.6),("Leader School",9.6),
("Talent Academy",13.4),("Westminster",15.5),("Invento",17.9),("Cambridge",20.9),("British School",22.7),("Tashkent Intl. School",27.6)]
assert len(F)==37
bands=[(0,5,"under 5 million","#BCD0F3"),(5,7,"5–7 million","#8FB1EA"),(7,10,"7–10 million","#5A8BE0"),(10,20,"10–20 million","#2F6FD6"),(20,99,"over 20 million","#173F86")]
fig,ytop=poster("What a private\nschool costs","Monthly fee for first grade at 37 private schools in Tashkent,\nin million soums, 2026/27","TASHKENT   ·   SCHOOLS")
ax,T,R=canvas(fig); x0=60; bw=1880/5; base=360; top=ytop*H-95; g=8; bh=(top-base)/12-g
for i,(a,b,lab,c) in enumerate(bands):
    L=sorted([f for f in F if a<=f[1]<b],key=lambda q:q[1]); x=x0+i*bw+7; w=bw-14
    for j,(n,v) in enumerate(L):
        y=base+j*(bh+g); R(x,y,w,bh,c,14,3); ink='white' if i>1 else INK
        room=w-38-(92 if v>=10 else 72)-10; t=T(x+20,y+bh/2,n,11.6,fontweight='bold',color=ink,zorder=5)
        if width(fig,t)>room and ' ' not in n:
            while width(fig,t)>room: t.set_fontsize(t.get_fontsize()-.2)
        elif width(fig,t)>room:
            t.remove(); p=n.rsplit(' ',1); t=ax.text(x+20,y+bh/2,p[0]+'\n'+p[1],fontsize=10.8,fontweight='bold',color=ink,va='center',linespacing=1.08,zorder=5)
            while width(fig,t)>room: t.set_fontsize(t.get_fontsize()-.2)
        T(x+w-18,y+bh/2,f"{v:.1f}",12.5,ha='right',color=ink,zorder=5)
    T(x+w/2,base+len(L)*(bh+g)+26,f"{len(L)} schools",12,ha='center',color=TEXT)
    t=T(x+w/2,base-50,lab,13.4,fontweight='bold',ha='center'); assert width(fig,t)<bw-12,lab
    T(x+w/2,base-100,"soums a month",12,ha='center',color=TEXT)
ax.plot([x0,1940],[base-14,base-14],color=INK,lw=2)
done(fig,"241_Private_School_Fees","Source: Afisha.uz, 6 August 2026, the lowest first-grade price of each school. Yearly fees are divided by 10 months; the dollar fee is counted\nat 12,000 soums. Entry fees are not included. One school with free tuition is left out.")
