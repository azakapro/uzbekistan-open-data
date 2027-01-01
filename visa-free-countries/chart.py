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
import random
import matplotlib.transforms as mt
# Countries: Ministry of Foreign Affairs of Uzbekistan, gov.uz, list updated 26 November 2026 (29 with full visa-free entry).
# Days: longest single visit under the rules of each country, read on 1 January 2027. None = no official number found.
L=[('Georgia',365),('Antigua and\nBarbuda',180),('Armenia',180),('Azerbaijan',90),('Belarus',90),('Moldova',90),('Russia',90),('Suriname',90),('Türkiye',90),('Ukraine',90),
('Kyrgyzstan',60),('China',30),('Jordan',30),('Kazakhstan',30),('Malaysia',30),('Micronesia',30),('Mongolia',30),('Philippines',30),('Qatar',30),('St Vincent and\nthe Grenadines',30),('Tajikistan',30),('UAE',30),
('Barbados',28),('Dominica',21),('Iran',15),('Oman',14),('Grenada',None),('Haiti',None),('Palestine',None)]
MFA="Antigua and Barbuda,Armenia,Azerbaijan,Barbados,Belarus,Dominica,Georgia,Haiti,Grenada,Iran,Jordan,Qatar,Kazakhstan,Kyrgyzstan,Malaysia,Micronesia,Moldova,China,Mongolia,UAE,Oman,Palestine,Philippines,Russia,St Vincent and the Grenadines,Suriname,Tajikistan,Türkiye,Ukraine".split(',')
assert len(L)==len(MFA)==29 and {n.replace('\n',' ') for n,_ in L}==set(MFA)
fig,ytop=poster("No visa\nneeded","29 countries that let in Uzbek citizens without a visa,\nand for how many days","TRAVEL   ·   UZBEK PASSPORT")
ax,T,R=canvas(fig); top=ytop*H-50; bot=238; nc,nr=5,6; cw,ch=1900/nc,(top-bot)/nr
col=lambda d: '#8A8F9C' if d is None else '#2F6FD6' if d>=90 else '#1E8E62' if d>=30 else '#C9661A'
rnd=random.Random(4)
for i,(n,d) in enumerate(L):
    r=i//nc; off=cw/2 if r==nr-1 else 0
    cx=50+cw*(i%nc+.5)+off; cy=top-ch*(r+.5); a=rnd.uniform(-6,6); c=col(d); sh=i%3
    tr=mt.Affine2D().rotate_deg_around(cx,cy,a)+ax.transData; w,h=cw*.89,ch*.80
    if sh==0:
        for q,lw,rr in ((0,3.0,22),(12,1.0,12)): ax.add_patch(FancyBboxPatch((cx-w/2+q,cy-h/2+q),w-2*q,h-2*q,boxstyle=f"round,pad=0,rounding_size={rr}",fc=c+'12' if q==0 else 'none',ec=c,lw=lw,transform=tr,zorder=2))
    elif sh==1:
        for q,lw in ((0,3.0),(12,1.0)): ax.add_patch(Ellipse((cx,cy),w*1.03-2*q,h*1.07-2*q,fc=c+'12' if q==0 else 'none',ec=c,lw=lw,transform=tr,zorder=2))
    else:
        for q,lw in ((0,3.0),(12,1.0)):
            ww,hh=w/2-q,h/2-q; ax.add_patch(Polygon([(cx-ww,cy),(cx-ww*.80,cy+hh),(cx+ww*.80,cy+hh),(cx+ww,cy),(cx+ww*.80,cy-hh),(cx-ww*.80,cy-hh)],closed=True,fc=c+'12' if q==0 else 'none',ec=c,lw=lw,transform=tr,zorder=2))
    two='\n' in n; rad=math.radians(a)
    def P(dx,dy): return cx+dx*math.cos(rad)-dy*math.sin(rad),cy+dx*math.sin(rad)+dy*math.cos(rad)
    x,y=P(0,ch*(.18 if not two else .165)); tx=ax.text(x,y,n.upper(),fontsize=12 if not two else 8.7,fontweight='bold',color=c,ha='center',va='center',zorder=4,linespacing=1.05)
    while width(fig,tx)>w*(.68 if sh==1 else .80): tx.set_fontsize(tx.get_fontsize()-.2)
    tx.set_rotation(a)
    x,y=P(0,-ch*(.13 if not two else .175))
    if d is None: ax.text(x,y,"days not\npublished",fontsize=11,color=c,ha='center',va='center',rotation=a,zorder=4,linespacing=1.15)
    else: ax.text(x,y,str(d),fontsize=30 if not two else 25,fontweight='bold',color=c,ha='center',va='center',rotation=a,zorder=4)
done(fig,"239_Visa_Free_Countries","Countries: Ministry of Foreign Affairs of Uzbekistan, list of 26 November 2026. Days: the longest single visit under each country's own rules,\nread through Vizasiz.uz and Tezkun.uz on 1 January 2027. Rules change: check with the embassy before you travel.")
