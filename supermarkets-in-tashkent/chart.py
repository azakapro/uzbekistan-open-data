import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import math, random
from collections import Counter
import csv, json
D=json.load(open('../tashkent-metro-reach/data.json'))['polys']  # district borders, OpenStreetMap
out=[(r['chain'],r['format'],float(r['lat']),float(r['lon']),r['district']) for r in csv.DictReader(open('tashkent_supermarkets.csv'))]
import matplotlib.patheffects as pe
ORANGE="#E2761B"; DARK="#2B2140"
COL={'Korzinka':BLUE,'Havas':ORANGE,'Makro':DARK}
T_K,T_H,T_E="#D3E2FA","#FBDFC4","#EAE6DB"
tot=Counter(x[0] for x in out); c=Counter((x[4],x[0]) for x in out)
assert (tot['Korzinka'],tot['Havas'],tot['Makro'])==(195,187,31)
def lead(k):
    d=c[k,'Korzinka']-c[k,'Havas']
    return T_K if d>=3 else T_H if d<=-3 else T_E
fig,ytop=poster("The supermarket race\nfor Tashkent","Every Korzinka, Havas and Makro store in the city, December 2026","TASHKENT   ·   SUPERMARKETS")
kx=math.cos(math.radians(41.3))
ax=fig.add_axes([0.04,0.215,0.92,ytop-0.005-0.215]); ax.axis('off'); ax.set_aspect('equal')
for k,v in D.items():
    ax.fill([x*kx for x,y in v],[y for x,y in v],fc=lead(k),ec="white",lw=2.2,zorder=1)
random.seed(1); pts=[x for x in out if x[0]!='Makro']; random.shuffle(pts)
for z,g in ((3,pts),(4,[x for x in out if x[0]=='Makro'])):
    ax.scatter([x[3]*kx for x in g],[x[2] for x in g],s=30,c=[COL[x[0]] for x in g],ec='white',lw=0.6,zorder=z)
NAMES={'Yashnobod':'Yashnabad','Uchtepa':'Uchtepa','Shayxontohur':'Shaykhantahur','Olmazor':'Almazar','Chilonzor':'Chilanzar','Yakkasaroy':'Yakkasaray','Sergeli':'Sergeli','Bektemir':'Bektemir','Mirobod':'Mirabad','Yunusobod':'Yunusabad','Mirzo Ulugbek':'Mirzo Ulugbek','Yangihayot':'Yangihayot'}
import numpy as np
from matplotlib.path import Path
ax.autoscale_view(); fig.canvas.draw(); rd=fig.canvas.get_renderer(); inv=ax.transData.inverted()
PT=np.array([[x[3]*kx,x[2]] for x in out]); placed=[]; pad=0.0016
for k,n in NAMES.items():
    t=ax.text(69.25*kx,41.3,n,fontsize=10.5,fontweight='bold'); bb=t.get_window_extent(rd).transformed(inv); w,h=bb.width,bb.height*0.8; t.remove()
    V=np.array([(x*kx,y) for x,y in D[k]]); P=Path(V); cen=PT[[i for i,x in enumerate(out) if x[4]==k]].mean(0); best=None
    for x in np.arange(V[:,0].min(),V[:,0].max(),0.0008):
        for y in np.arange(V[:,1].min(),V[:,1].max(),0.0008):
            cor=[(x+i*w/2,y+j*h/2) for i in (-1,-.5,0,.5,1) for j in (-1,1)]; ins=P.contains_points(cor).sum()
            if ins<8: continue
            if any(abs(x-a)<(w+q)/2+pad and abs(y-b)<h+pad for a,b,q in placed): continue
            hit=((abs(PT[:,0]-x)<w/2+pad)&(abs(PT[:,1]-y)<h/2+pad)).sum()
            sc=hit*10+(10-ins)*2+np.hypot(x-cen[0],y-cen[1])*60
            if best is None or sc<best[0]: best=(sc,x,y,hit,ins)
    _,x,y,hit,ins=best; placed.append((x,y,w)); print(n,'covers',hit,'inside',ins)
    ax.text(x,y,n,ha='center',va='center',fontsize=10.5,fontweight='bold',color=INK,zorder=6,path_effects=[pe.withStroke(linewidth=2,foreground=lead(k))])

# totals
for x,h in ((0.06,'Korzinka'),(0.37,'Havas'),(0.66,'Makro')):
    fig.text(x,0.193,str(tot[h]),fontsize=27,fontweight='bold',color=COL[h],va='center')
    fig.text(x+(0.103 if h!='Makro' else 0.072),0.193,h,fontsize=14,color=INK,va='center')
# area key
ks=[(T_K,'More Korzinka'),(T_H,'More Havas'),(T_E,'About equal')]
for x,(q,l) in zip((0.06,0.37,0.66),ks):
    fig.add_artist(FancyBboxPatch((x+0.003,0.143),0.030,0.016,boxstyle="round,pad=0,rounding_size=0.004",fc=q,ec="none",transform=fig.transFigure))
    fig.text(x+0.045,0.151,l,fontsize=11.5,color=TEXT,va='center')
footer(fig,"Stores listed on korzinka.uz, havasfood.uz and makromarket.uz, read 28 Dec 2026. Korzinka includes 73 Korzinka Mahalla shops.\n"
 "Area colour: a lead of 3 or more stores; a smaller gap counts as about equal. City districts: OpenStreetMap.")
fig.savefig("image.png",facecolor=BG)
L={T_K:[],T_H:[],T_E:[]}
for k in D: L[lead(k)].append(k)
print(L)
