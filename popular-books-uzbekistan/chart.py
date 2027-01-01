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
HOT="Odam bo'lish qiyin"
P=[("Uzum Market","2026",[(HOT,"O'lmas Umarbekov"),("U va uning mushugi","Makoto Shinkai"),("Kitob oshxonasi","Kim Jee Hye"),("Restoran 06:06:06","Pom Yu Jin")]),
("Asaxiy","2026",[("Latte omili","David Bach, John David Mann"),("Atom odatlar","James Clear"),("Molxona","George Orwell"),("Zukkolar va landavurlar","Malcolm Gladwell")]),
("Mutolaa app","December 2026",[(HOT,"O'lmas Umarbekov"),("O'tkan kunlar","Abdulla Qodiriy"),("Kichkina shahzoda","Antoine de Saint-Exupéry"),("Jinoyat va jazo","Fyodor Dostoevsky")]),
("Book.uz","December 2026",[("Qo'zichoqlar sukunati","Thomas Harris"),("So'ng","Stephen King"),("Ulug' saltanat","Muhammad Ali"),("Qizil ajdarho","Thomas Harris")])]
fig,ytop=poster("What Uzbekistan\nreads","The four most popular books in three shops and a reading app, No. 1 on top.\nOne Uzbek novel, in orange, leads twice","UZBEKISTAN   ·   BOOKS")
ax,T,R=canvas(fig); top=ytop*H-62; bot=222; ch=(top-bot)/2; cw=860; BH=157
OFF=[(4,26,-4,16),(20,0,24,8),(14,-2,26,6),(0,22,2,20)]
for i,(shop,per,bk) in enumerate(P):
    cx=120+(i%2)*(cw+40); cy=top-(i//2)*ch; t=T(cx,cy-50,shop,20,fontweight='bold',color=INK); T(cx+width(fig,t)+24,cy-54,per,12.5,color=MUTED)
    y=cy-112-BH
    for j,(n,a) in enumerate(bk):
        col=ORANGE if n==HOT else "#2F6FD6"; x=cx+OFF[i][j]; w=cw-40; R(x,y,w,BH-9,col,16,3)
        for q in (24,40): R(x+q,y,6,BH-9,'white',0,4,alpha=.45)
        R(x+w-30,y,6,BH-9,'white',0,4,alpha=.45)
        t=T(x+72,y+100,n,18.5,fontweight='bold',color='white',zorder=6)
        while width(fig,t)>w-72-52: t.set_fontsize(t.get_fontsize()-.2)
        T(x+72,y+40,a,12,color='white',zorder=6); y-=BH
    R(cx-6,y+BH-16,cw+2,14,"#8A6B4A",4,2)
done(fig,"247_What_Uzbekistan_Reads","Uzum Market: its top hit of 2026 and three more hits, in no order (Afisha.uz, November 2026). Asaxiy: its own editions, by sales in 2026.\nMutolaa and Book.uz: top of the month on their sites, read on 1 January 2027.")
