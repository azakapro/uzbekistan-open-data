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

fig,ytop=poster("From 43\nto 3,000","Uzum pickup points in Uzbekistan. One box = 50 points","ONLINE SHOPPING   ·   UZBEKISTAN")
ax,T,R=canvas(fig)
S=[("2022",43,"43"),("2023",345,"345"),("2024",934,"934"),("2025",1500,"1,500"),("Dec 2026",3000,"3,000+")]
b=106; base=345; cols=[1,2,3,3,5]; tot=sum(cols)*b; gap=(1760-tot)/4; x=120
for (yr,v,lab),cw in zip(S,cols):
    last=yr.startswith("Dec"); n=max(1,round(v/50)); w=cw*b; print(yr,v,n)
    for i in range(n):
        r,cc=divmod(i,cw); X,Yb=x+cc*b,base+r*b
        R(X+3,Yb+3,b-6,b-6,"#7B3FE4" if last else "#C3A9F3",8,3); R(X+b/2-10,Yb+3,20,b-6,"#FFFFFF",0,4,alpha=.45)
    top=base+math.ceil(n/cw)*b
    T(x+w/2,top+(70 if last else 56),lab,34 if last else 21,fontweight='bold',ha='center',color="#7B3FE4" if last else INK); T(x+w/2,base-48,yr,16,ha='center',color=TEXT); x+=w+gap
ax.plot([120,1880],[base-4]*2,color=INK,lw=2)
done(fig,"234_Uzum_Pickup_Points","End of each year; 2026 as of 1 December. Company figures.\nSources: Uzum results for 2023 and 2025; Spot.uz (23 Oct and 1 Dec 2026).")
