import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import csv
from collections import OrderedDict
R=list(csv.DictReader(open("global_tech_offices_tashkent.csv")))
ISO={'USA':'us','China':'cn','South Korea':'kr','Sweden':'se','Singapore':'sg','Russia':'ru','Latvia':'lv'}
G=OrderedDict((c,[r['company'] for r in R if r['home_country']==c]) for c in ISO)
G['USA'].sort(key=lambda n:['Visa','Mastercard','EPAM','Dyninno','Vention','Exadel','Itransition'].index(n))
assert sum(map(len,G.values()))==len(R)==17
W,H=2000,2500
fig,ytop=poster("Global tech\nhas landed","17 international tech companies with an office in Tashkent, by home country","TASHKENT   ·   GLOBAL TECH")
ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
BOARD="#171B24"; TILE="#2A303D"; EMPTY="#20252F"; AMBER="#FFC43D"; WHITE="#F7F5EF"
def rr(x,y,w,h,r,c,z): ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=c,ec='none',zorder=z))
top=ytop*H-62; bot=236; x0,x1=120,1880
rr(x0,bot,x1-x0,top-bot,28,BOARD,2)
F=dict(va='baseline',zorder=6)
def T(x,cy,t,fs,**k): ax.text(x,cy-0.727*fs*fig.dpi/72/2,t,fontsize=fs,fontweight='bold',**F,**k)
hy=top-60
T(x0+44,hy,"ARRIVALS",17,color=AMBER)
T(x1-44,hy,"TASHKENT",17,color=AMBER,ha="right")
SPLIT={'Corporate Solutions Group':['CORPORATE','SOLUTIONS GROUP']}
N=15; tx=x0+610; tw=(x1-44-tx)/N
gap=17; y=top-112; avail=y-bot-24
rh=(avail-gap*(len(G)-1))/18
for c,names in G.items():
    img=plt.imread(f"flags/{ISO[c]}.png")
    lines=[(p,j==0) for n in names for j,p in enumerate(SPLIT.get(n,[n.upper()]))]
    for i,(s,first) in enumerate(lines):
        cy=y-rh/2; th=rh-10
        r=rh*0.37
        if first: ax.imshow(img,extent=(x0+44,x0+44+2*r,cy-r,cy+r),zorder=5,interpolation='lanczos')
        if i==0:
            T(x0+136,cy,c,15.5,color=WHITE)
            T(tx-40,cy,str(len(names)),19,color=AMBER,ha='right')
        assert len(s)<=N
        for k in range(N):
            ch=s[k] if k<len(s) else ' '
            rr(tx+k*tw+2,cy-th/2,tw-4,th,6,TILE if ch!=' ' else EMPTY,3)
            if ch!=' ': T(tx+(k+.5)*tw,cy,ch,18.5,color=WHITE,ha='center')
        ax.plot([tx,x1-44],[cy,cy],color=BOARD,lw=0.9,zorder=7,alpha=.75)
        y-=rh
    y-=gap
ax.set_xlim(0,W); ax.set_ylim(0,H); ax.set_aspect('auto')
footer(fig,"Only companies whose Tashkent office is confirmed by the company itself or an official or news source; not a full list.\n"
 "IT Park alone had 1,095 residents with foreign capital from 75 countries in July 2026 (it-park.uz). Checked 28 Dec 2026.")
fig.savefig("image.png",facecolor=BG)
