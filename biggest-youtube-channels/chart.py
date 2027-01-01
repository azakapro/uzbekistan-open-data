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
Y=[("RizaNovaUZ","music and films",15.1,"not stated"),("Jamshid Jamshid","gym pranks",10.6,"United States"),("UzbekFilmsHD","series",8.08,"not stated"),("Sevimli TV","TV channel",7.61,"United States"),("ZO'R TV","TV channel",7.05,"United States"),("YangiKulgu","comedy",6.37,"United States"),("Milliy TV","TV channel",6.11,"not stated"),("OMONXON","challenges",4.47,"United States"),("KunUZ","news",4.23,"Kazakhstan"),("Million Jamoasi","comedy",4.20,"Uzbekistan")]
fig,ytop=poster("Uzbekistan's biggest\nYouTube channels","Million subscribers, 1 January 2027","UZBEKISTAN   ·   YOUTUBE")
ax,T,R=canvas(fig); top=ytop*H-75; bot=265; h=(top-bot)/10; x0,x1=120,1610; RD="#E0322B"
for i,(n,t,v,c) in enumerate(Y):
    y=top-h*(i+.5); a=T(x0,y+36,n,16.5,fontweight='bold'); w=width(fig,a); T(x0+w+22,y+34,t,11.5,color=MUTED)
    R(x0,y-36,x1-x0,16,"#DDD8CC",8,2); e=x0+(x1-x0)*v/15.1; R(x0,y-36,e-x0,16,RD,8,3); ax.add_patch(Circle((e,y-28),19,fc=RD,ec='white',lw=2.5,zorder=5))
    T(1880,y+4,f"{v:.2f}" if v<10 else f"{v:.1f}",23,fontweight='bold',ha='right',color=INK)
done(fig,"245_Biggest_YouTube_Channels","Subscribers as shown on YouTube on 1 January 2027. Channels in Uzbek or run from Uzbekistan, found through 229 searches on YouTube.\nSubscribers can live in any country.")
