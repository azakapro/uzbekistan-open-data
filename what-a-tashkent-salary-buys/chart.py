import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import json, math, numpy as np
from matplotlib.path import Path
import matplotlib.patheffects as pe
ORANGE="#E2761B"; RED="#C22F3D"; GREEN="#1E9E6A"; DARK="#171B24"; AMBER="#FFC43D"
W,H=2000,2500
def canvas(fig):
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
    def T(x,y,t,fs,**k):
        k.setdefault('color',INK); return ax.text(x,y-0.727*fs*250/72/2,t,fontsize=fs,va='baseline',**k)
    def R(x,y,w,h,c,r=0,z=2,**k):
        p=FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=c,ec=k.pop('ec','none'),zorder=z,**k) if r else plt.Rectangle((x,y),w,h,fc=c,ec=k.pop('ec','none'),zorder=z,**k)
        ax.add_patch(p); return p
    return ax,T,R
def flag(ax,c,x,y,r,z=6): ax.imshow(plt.imread(f"flags/{c}.png"),extent=(x-r,x+r,y-r,y+r),zorder=z,interpolation='lanczos'); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.set_aspect('auto')
def done(fig,name,note):
    footer(fig,note); fig.savefig("image.png",facecolor=BG); plt.close(fig)

gross=12300800; sal=round(gross*.88)
IT=[("metro rides",2500,"card or phone payment"),("cappuccinos",25000,"Safia"),("chicken combos",35000,"KFC, sale price"),("lavash",37000,"Oqtepa Lavash, big size"),("cinema tickets",80000,"Magic Cinema, standard hall"),("gym months",1200000,"LemonFit, cheapest month"),("m² of a flat",11000000,"Yangihayot, the cheapest district"),("iPhone 17",15899000,"iSpace, 256 GB")]
fig,ytop=poster("One Tashkent\nsalary buys","How many of each, for the average 10.8 million soums a month","PRICES   ·   TASHKENT")
ax,T,R=canvas(fig); rx,rw=200,1600; rt=ytop*H-30; rb=275; z=40
zz=[(rx,rb+30)]+[(rx+i*rw/z,rb+(0 if i%2 else 30)) for i in range(1,z+1)]
ax.add_patch(plt.Polygon([(rx+14,rt-14)]+[(p+14,q-14) for p,q in zz]+[(rx+rw+14,rt-14)],fc="#DDD8CB",ec='none',zorder=1)); ax.add_patch(plt.Polygon([(rx,rt)]+zz+[(rx+rw,rt)],fc="white",ec="#E2DDD0",lw=1,zorder=2))
M=dict(family='DejaVu Sans Mono',zorder=5); L0,R0=rx+80,rx+rw-80
def dash(y): ax.plot([L0,R0],[y,y],color=MUTED,lw=1.5,ls=(0,(4,3)),zorder=4)
y0=rt-85; ye=rb+262; st=(y0-ye)/len(IT); y=y0
for n,p,where in IT:
    v=sal/p; q=f"{int(v):,}" if v>=2 else f"{v:.1f}" if v<.95 else f"{v:.2f}"
    print(n,p,v,q)
    T(L0+330,y-16,q,33,ha='right',fontweight='bold',color=BLUE,**M); T(L0+375,y,"× "+n,18.5,fontweight='bold',**M); T(L0+375,y-52,"  "+where,11.5,color=MUTED,**M); T(R0,y,f"{p:,}",14,ha='right',color=TEXT,**M); y-=st
dash(rb+262); T(L0,rb+198,"SALARY",20,fontweight='bold',**M); T(R0,rb+198,f"{sal:,}",20,ha='right',fontweight='bold',**M)
T(L0,rb+124,"average for Jan–Sep 2026, after 12% income tax, soums",12,color=MUTED,**M); T(L0,rb+78,"the median is much lower: 5,976,256 after tax",12,color=MUTED,**M)
done(fig,"236_Salary_Receipt","Before tax: average 12,300,800, median 6,791,200 (Jan–Aug); farms and small firms not counted. Prices: Nov–Dec 2026, flat 1 Sep.\nSources: National Statistics Committee, Cadastre Agency, the shops' own sites, city fares, OrgCatalog (coffee).")
