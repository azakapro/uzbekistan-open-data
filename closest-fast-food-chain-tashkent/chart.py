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

import csv
D=json.load(open('../tashkent-metro-reach/data.json'))['polys']
rows=list(csv.DictReader(open('fast_food_branches_tashkent.csv')))
load=lambda ch:[(r['branch'],float(r['lat']),float(r['lon'])) for r in rows if r['chain']==ch]
kx=math.cos(math.radians(41.3)); P={k:Path(v) for k,v in D.items()}
inside=lambda la,lo:any(p.contains_point((lo,la)) for p in P.values())
CH=[('Oqtepa Lavash','Oqtepa Lavash',RED),('Evos','Evos',GREEN),('KFC','KFC',BLUE)]
S=[[x for x in load(f) if inside(x[1],x[2])] for _,f,_ in CH]
print({n:len(s) for (n,_,_),s in zip(CH,S)}, 'KFC outside:',[x for x in load('KFC') if not inside(x[1],x[2])])
allv=np.array([q for v in D.values() for q in v]); x0,x1,y0,y1=allv[:,0].min(),allv[:,0].max(),allv[:,1].min(),allv[:,1].max()
N=1400; gx=np.linspace(x0,x1,N); gy=np.linspace(y0,y1,N); X,Y=np.meshgrid(gx,gy); pts=np.c_[X.ravel(),Y.ravel()]
q=np.c_[pts[:,0]*kx,pts[:,1]]; dm=np.zeros(len(pts),int)-1
for i,(k,p) in enumerate(P.items()): dm[p.contains_points(pts)]=i
m=dm>=0
d=np.array([np.min([((q-np.array([s[2]*kx,s[1]]))**2).sum(1) for s in s_],0) for s_ in S]); win=d.argmin(0)
share=[(win[m]==i).mean()*100 for i in range(3)]; print('share',[round(v,1) for v in share],sum(share))
print('mean km to nearest of any',np.sqrt(d.min(0)[m]).mean()*111.2,'within 1 km',(np.sqrt(d.min(0)[m])*111.2<1).mean())
for i,k in enumerate(P):
    w=win[dm==i]; print(k,[round((w==j).mean()*100) for j in range(3)])
# robustness: two uncertain KFC positions moved 500 m
for dx,dy in ((.006,0),(-.006,0),(0,.0045),(0,-.0045)):
    k2=[(n,la+(dy if n in('KFC Yunusabad Gallery',) else 0),lo+(dx if n in('KFC Yunusabad Gallery',) else 0)) for n,la,lo in S[2]]
    d2=np.min([((q-np.array([s[2]*kx,s[1]]))**2).sum(1) for s in k2],0); w2=np.array([d[0],d[1],d2]).argmin(0); print('moved',[round((w2[m]==i).mean()*100,1) for i in range(3)])
rgb=lambda c:[int(c[j:j+2],16)/255 for j in (1,3,5)]
img=np.zeros((N*N,4))
for i,(_,_,c) in enumerate(CH): img[m&(win==i)]=[*rgb(c),.32]
fig,ytop=poster("Lavash borders","Oqtepa Lavash, Evos or KFC: every point of Tashkent,\ncoloured by the closest branch","TASHKENT   ·   FAST FOOD")
ax=fig.add_axes([0.02,0.19,0.96,ytop-0.005-0.19]); ax.axis('off'); ax.set_aspect('equal')
ax.imshow(img.reshape(N,N,4),extent=(x0*kx,x1*kx,y0,y1),origin='lower',zorder=1,interpolation='bilinear')
for v in D.values(): ax.plot([a[0]*kx for a in v]+[v[0][0]*kx],[a[1] for a in v]+[v[0][1]],color='white',lw=1.6,zorder=2)
for s,(_,_,c) in zip(S,CH): ax.scatter([a[2]*kx for a in s],[a[1] for a in s],s=54,c=c,ec='white',lw=1,zorder=4)
dots=np.array([[z[2]*kx,z[1]] for s_ in S for z in s_])
for n,p in P.items():
    hw,hh=len(n)*.00185+.001,.0034; best=None
    v=np.array(D[n]); 
    for lo in np.linspace(v[:,0].min(),v[:,0].max(),70):
        for la in np.linspace(v[:,1].min(),v[:,1].max(),70):
            c=[(lo+i*hw/kx,la+j*hh) for i in (-1,-.5,0,.5,1) for j in (-1,0,1)]
            ins=sum(p.contains_point(z) for z in c)
            if ins<11: continue
            dx=np.maximum(np.abs(dots[:,0]-lo*kx)-hw,0); dy=np.maximum(np.abs(dots[:,1]-la)-hh,0); dist=min(np.hypot(dx,dy).min(),.0045)
            cen=np.hypot((lo-v[:,0].mean())*kx,la-v[:,1].mean()); sc=dist*6+ins*.0012-cen*.12
            if best is None or sc>best[0]: best=(sc,lo,la,dist,ins)
    print(n,best)
    ax.text(best[1]*kx,best[2],n,fontsize=10.5,fontweight='bold',color=INK,ha='center',va='center',zorder=3,path_effects=[pe.withStroke(linewidth=3,foreground='white')])
ax.set_xlim(x0*kx,x1*kx); ax.set_ylim(y0,y1)
for x,(n,_,c),s,sh in zip((0.06,0.375,0.69),CH,S,share):
    fig.text(x,0.163,f"{sh:.0f}%",fontsize=34,fontweight='bold',color=c,va='center')
    fig.text(x,0.127,n,fontsize=15,fontweight='bold',color=INK,va='center')
    fig.text(x,0.105,f"{len(s)} branches",fontsize=12,color=TEXT,va='center')
done(fig,"233_Lavash_Borders","Share of the city's area where the chain's branch is the closest, in a straight line. Branches inside the city, 30 Dec 2026.\nSources: oqtepalavash.uz, evos.uz, kfc.com.uz; KFC addresses placed and borders drawn with OpenStreetMap.")
