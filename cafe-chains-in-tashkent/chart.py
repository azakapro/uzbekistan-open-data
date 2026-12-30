import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import math
from collections import Counter
import csv, json
D=json.load(open('../tashkent-metro-reach/data.json'))['polys']  # district borders, OpenStreetMap
C=[(r['chain'],r['branch_or_address'],float(r['lat']) if r['lat'] else None,float(r['lon']) if r['lon'] else None,r['position_source'],r['district']) for r in csv.DictReader(open('tashkent_cafe_chains.csv'))]
import matplotlib.patheffects as pe
ORANGE="#E2761B"; RED="#C22F3D"; DARK="#2B2140"; TINT="#EAE6DB"
CH=['Safia','Bon!','Costa Coffee','B&B']; COL=dict(zip(CH,(BLUE,ORANGE,RED,DARK)))
tot=Counter(x[0] for x in C); assert [tot[c] for c in CH]==[124,29,8,8]
out=[x for x in C if x[2]]; assert len(C)-len(out)==3
assert len({x[5] for x in out if x[0]=='Safia'})==12 and not [x for x in out if x[0]!='Safia' and x[5] in ('Bektemir','Yangihayot')] and all(x[5] in D for x in out)
fig,ytop=poster("A Safia in\nevery district","Four café chains of Tashkent on one map, December 2026","TASHKENT   ·   CAFÉ CHAINS")
kx=math.cos(math.radians(41.3))
ax=fig.add_axes([0.04,0.185,0.92,ytop-0.005-0.185]); ax.axis('off'); ax.set_aspect('equal')
for k,v in D.items(): ax.fill([x*kx for x,y in v],[y for x,y in v],fc=TINT,ec="white",lw=2.2,zorder=1)
for z,c in enumerate(CH):
    g=[x for x in out if x[0]==c]
    ax.scatter([x[3]*kx for x in g],[x[2] for x in g],s=34 if z==0 else 58,c=COL[c],ec='white',lw=0.8,zorder=3+z*0.1)
NAMES={'Yashnobod':'Yashnabad','Uchtepa':'Uchtepa','Shayxontohur':'Shaykhantahur','Olmazor':'Almazar','Chilonzor':'Chilanzar','Yakkasaroy':'Yakkasaray','Sergeli':'Sergeli','Bektemir':'Bektemir','Mirobod':'Mirabad','Yunusobod':'Yunusabad','Mirzo Ulugbek':'Mirzo Ulugbek','Yangihayot':'Yangihayot'}
import numpy as np
from matplotlib.path import Path
ax.autoscale_view(); fig.canvas.draw(); rd=fig.canvas.get_renderer(); inv=ax.transData.inverted()
PT=np.array([[x[3]*kx,x[2]] for x in out]); placed=[]; pad=0.0016
for k,n in NAMES.items():
    t=ax.text(69.25*kx,41.3,n,fontsize=10.5,fontweight='bold'); bb=t.get_window_extent(rd).transformed(inv); w,h=bb.width,bb.height*0.8; t.remove()
    V=np.array([(x*kx,y) for x,y in D[k]]); P=Path(V); cen=PT[[i for i,x in enumerate(out) if x[5]==k]].mean(0); best=None
    for x in np.arange(V[:,0].min(),V[:,0].max(),0.0008):
        for y in np.arange(V[:,1].min(),V[:,1].max(),0.0008):
            cor=[(x+i*w/2,y+j*h/2) for i in (-1,-.5,0,.5,1) for j in (-1,1)]; ins=P.contains_points(cor).sum()
            if ins<8: continue
            if any(abs(x-a)<(w+q)/2+pad and abs(y-b)<h+pad for a,b,q in placed): continue
            hit=((abs(PT[:,0]-x)<w/2+pad)&(abs(PT[:,1]-y)<h/2+pad)).sum()
            sc=hit*10+(10-ins)*2+np.hypot(x-cen[0],y-cen[1])*60
            if best is None or sc<best[0]: best=(sc,x,y,hit,ins)
    _,x,y,hit,ins=best; placed.append((x,y,w)); print(n,'covers',hit,'inside',ins)
    ax.text(x,y,n,ha='center',va='center',fontsize=10.5,fontweight='bold',color=INK,zorder=6,path_effects=[pe.withStroke(linewidth=2,foreground=TINT)])


for x,c,dx in ((0.06,'Safia',0.103),(0.335,'Bon!',0.074),(0.545,'Costa Coffee',0.043),(0.795,'B&B',0.043)):
    fig.text(x,0.158,str(tot[c]),fontsize=27,fontweight='bold',color=COL[c],va='center')
    fig.text(x+dx,0.158,c,fontsize=14,color=INK,va='center')
footer(fig,"Sources: safiabakery.uz; Visa (Bon! branch list); Golden Pages (Costa Coffee); OpenStreetMap (B\u0026B, positions, districts). Checked Dec 2026.\n"
 "Three cafés are counted but not drawn: their exact address was not found. Safia includes 7 S express points.")
fig.savefig("image.png",facecolor=BG)
