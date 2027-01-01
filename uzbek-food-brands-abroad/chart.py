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
C=topo("countries-50m.json"); LO0,LO1=-86,98; LA0,LA1=8,69; S=2000/(LO1-LO0); k=.66
Y0=905; X=lambda lo:(lo-LO0)*S; Y=lambda la:Y0+(la-LA0)*S/k; YT=Y(LA1)
fig,ytop=poster("From Tashkent\nto New York","Six food brands from Tashkent that opened abroad","UZBEK BRANDS   ·   ABROAD")
ax,T,R=canvas(fig); print('map',Y0,round(YT),'text',round(ytop*H)); clip=plt.Rectangle((0,Y0),W,YT-Y0,transform=ax.transData)
HOME="#2F6FD6"; HOST="#C3D5F4"; halo=[pe.withStroke(linewidth=4.5,foreground=BG)]; HS=('Kazakhstan','Tajikistan','Azerbaijan','Saudi Arabia','United States of America')
assert all(h in C for h in HS)
for n,ps in C.items():
    for p in ps:
        ring=p[0]; xs=[q[0] for q in ring]
        if max(xs)-min(xs)>200: ring=[(a+360 if a<-60 else a,b) for a,b in ring]; xs=[q[0] for q in ring]   # Russia crosses the date line
        ys=[q[1] for q in ring]
        if n=='Antarctica' or max(xs)<LO0-3 or min(xs)>LO1+3 or max(ys)<LA0-3 or min(ys)>LA1+3: continue
        f=HOME if n=='Uzbekistan' else HOST if n in HS else "#EAE4D6"
        pt=Polygon([(X(a),Y(b)) for a,b in ring],closed=True,fc=f,ec=f if f=="#EAE4D6" else "white",lw=.7 if f=="#EAE4D6" else 1.1,zorder=1 if f=="#EAE4D6" else 2); ax.add_patch(pt); pt.set_clip_path(clip)
TAS=(69.24,41.31)
def arc(b,bend,c=ORANGE,lw=4.6):
    a0,b0,a1,b1=X(TAS[0]),Y(TAS[1]),X(b[0]),Y(b[1]); dx,dy=a1-a0,b1-b0; m=((a0+a1)/2-dy*bend,(b0+b1)/2+dx*bend)
    ax.add_patch(PathPatch(Path([(a0,b0),m,(a1,b1)],[1,3,3]),fc='none',ec=c,lw=lw,zorder=4,capstyle='round'))
D=[("New York",(-74.0,40.7),-.26,(0,-50),'center'),("Madinah",(39.61,24.47),.16,(0,-50),'center'),("Baku",(49.87,40.4),-.16,(-26,0),'right'),("Astana",(71.43,51.13),.10,(0,46),'center'),("Almaty",(76.9,43.24),-.30,(-4,46),'left'),("Tajikistan",(68.78,38.56),.10,(14,-46),'center')]
for n,p,bend,(dx,dy),ha in D:
    arc(p,bend); x,y=X(p[0]),Y(p[1]); ax.add_patch(Circle((x,y),14,fc='white',ec=INK,lw=3.2,zorder=6)); T(x+dx,y+dy,n,14,fontweight='bold',ha=ha,zorder=8,path_effects=halo)
ax.add_patch(Circle((X(TAS[0]),Y(TAS[1])),19,fc=HOME,ec='white',lw=3.4,zorder=9))
T(X(TAS[0])-34,Y(TAS[1])+40,"Tashkent",14,fontweight='bold',ha='right',color=HOME,zorder=9,path_effects=halo)
CARD=[("Safia","11+","Kazakhstan and Tajikistan"),("Bellissimo Pizza","11","Kazakhstan"),("the Burger","2","Almaty and Baku"),("GŌSHT","1","New York"),("Zohid Kebab","1","Madinah"),("Mahmood Kebab","1","Madinah")]
cw,ch=865,186
for i,(b,n,t) in enumerate(CARD):
    x=120+(i%2)*(cw+30); y=Y0-45-ch-(i//2)*(ch+16); R(x,y,cw,ch,'white',20,2,ec="#E4DECF",lw=1.2)
    T(x+122,y+ch/2,n,31,fontweight='bold',color=ORANGE,ha='center'); T(x+250,y+ch/2+34,b,18,fontweight='bold'); T(x+250,y+ch/2-34,t,13,color=TEXT)
done(fig,"238_Uzbek_Brands_Abroad","Numbers are restaurants and cafés open abroad. Sources: Spot.uz (Bellissimo, 27 August; Safia, 29 July 2026), 1news.az (the Burger in Baku,\n26 September 2026), and the brands' own pages: gosht.com, zohidkebab.com, Instagram @mahmoodkebabksa. Borders: Natural Earth.")
