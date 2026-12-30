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

C=[("JAN",[("cn","NIO","electric cars")]),
("FEB",[("us","Techstars","startup accelerator"),("ru","KU: Ramen","restaurant")]),
("MAR",[]),
("APR",[("us","DoubleTree","hotel by Hilton")]),
("MAY",[("fr","ibis","hotel"),("ch","Mövenpick","hotel")]),
("JUN",[("ru","DNS","electronics store"),("am","Shirak Avia","airline")]),
("JUL",[("ru","MIUZ Diamonds","jewellery"),("kg","Asman Airlines","airline")]),
("AUG",[("ae","Etihad","airline")]),
("SEP",[("us","Amway","direct sales")]),
("OCT",[("us","Apple Pay","payments"),("us","Google Pay","payments")]),
("NOV",[("br","The Coffee","coffee shops"),("kr","Mom's Touch","burgers")]),
("DEC",[])]
nb=sum(len(b) for _,b in C); print('brands',nb,'countries',len({f for _,b in C for f,_,_ in b}))
fig,ytop=poster("New in town: 2026",f"{nb} foreign brands that came to Uzbekistan","YEAR IN REVIEW   ·   UZBEKISTAN")
ax,T,R=canvas(fig)
top=ytop*H-45; bot=285; g=26; cw=(1760-2*g)/3; ch=(top-bot-3*g)/4
for i,(mth,b) in enumerate(C):
    r,c=divmod(i,3); x=120+c*(cw+g); y=top-(r+1)*ch-r*g; col=BLUE if b else "#C9C5B8"
    R(x,y,cw,ch,"white" if b else "#F1EEE5",20,2,ec="#DDD8CB",lw=1.2); R(x,y+ch-74,cw,74,col,20,3); R(x,y+ch-74,cw,30,col,0,3); T(x+cw/2,y+ch-37,mth,15,ha='center',fontweight='bold',color='white',zorder=5)
    if not b: T(x+cw/2,y+(ch-74)/2,"none found",13,ha='center',color="#A9A595",zorder=5)
    n=len(b); s=(ch-74)/max(n,2.0)*(0.92 if n==3 else .85)
    for j,(f,name,what) in enumerate(b):
        cy=y+(ch-74)/2+((n-1)/2-j)*s; flag(ax,f,x+66,cy,34); T(x+122,cy+17,name,15.5,fontweight='bold',zorder=6); T(x+122,cy-25,what,11.5,color=MUTED,zorder=6)
done(fig,"237_New_in_Town_2026","The flag is the brand's home country; the month is the first opening, flight or launch. Read on 30 December 2026.\nSources: Spot.uz review of 2026, UzDaily, Etihad, CnEVPost, PrimaMedia, Hospitality & Catering News.")

import csv
