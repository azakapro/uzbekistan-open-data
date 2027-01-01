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
print(1.5e6/7225,1e6/29866,1.5e6/7225/(1e6/29866))
fig,ytop=poster("1 state kindergarten\n= 6 private ones","An average state kindergarten has about 208 children,\na private one about 33","UZBEKISTAN   ·   KINDERGARTENS")
ax,T,R=canvas(fig); ST="#2F6FD6"; PR=ORANGE
def house(x,y,w,h,roof,c,cols,rows,n,r):
    ax.add_patch(Polygon([(x-w*.05,y+h),(x+w/2,y+h+roof),(x+w*1.05,y+h)],closed=True,fc=c,zorder=2)); R(x,y,w,h,c,0,2)
    R(x+w*.035,y+w*.035,w*.93,h-w*.07,'#FFFFFF',0,3)
    gx,gy=w*.93/cols,(h-w*.07)/rows; k=0
    for j in range(rows):
        for i in range(cols):
            if k<n: ax.add_patch(Circle((x+w*.035+gx*(i+.5),y+w*.035+gy*(j+.5)),r,fc=c,zorder=4)); k+=1
    assert k==n
house(85,640,850,1010,185,ST,13,16,208,22)
for k in range(6):
    i,j=k%2,k//2; house(1090+i*440,640+j*(404),330,270,75,PR,6,6,33,17)
T(500,545,"7,225 state",22,fontweight='bold',color=ST,ha='center'); T(500,475,"1.5 million children",15,color=TEXT,ha='center')
T(1480,545,"29,866 private",22,fontweight='bold',color=PR,ha='center'); T(1480,475,"1 million children",15,color=TEXT,ha='center')
T(1000,345,"8 of 10 kindergartens are private, 6 of 10 children go to state ones",13.5,ha='center',fontweight='bold')
done(fig,"243_Kindergartens","One dot = one child. All of Uzbekistan, 2026. Private ones include family kindergartens at home. Numbers of children are rounded.\nSource: Accounts Chamber, opinion on the 2027 budget, reported by Gazeta.uz, 4 December 2026.")
