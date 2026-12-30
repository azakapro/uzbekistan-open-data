import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
import simple
simple.AUTHOR = "Azizullo Temirov  \u00b7  linkedin.com/in/azizullo"
import csv, math
R=list(csv.DictReader(open("startup_rounds_2026.csv")))
fig,ytop=poster("The 2026 startup skyline","Funding rounds of $1 million or more. One lit window = \\$1 million".replace("of $1","of \\$1"),"STARTUPS   ·   UZBEKISTAN")
ax=fig.add_axes([0.05,0.112,0.90,ytop-0.005-0.112]); ax.axis('off'); ax.set_aspect('equal')
GLOW="#FFD979"; WALL={0:BLUE}; OTHER="#5B6B86"; u=1.0
cols={'Uzum':6,'Datatruck':2,'Hupo':2,'egaranti':1,'Smartup':1}
sub={'Uzum':'Tashkent','Datatruck':'US, Uzbek roots','Hupo':'Singapore,\nUzbek co-founder','egaranti':'Turkey and\nUzbekistan','Smartup':'Tashkent'}
xs={'Uzum':1.0,'Datatruck':11.6,'Hupo':18.1,'egaranti':25.0,'Smartup':30.6}
for i,r in enumerate(R):
    n,v=r['startup'],float(r['usd_mln']); c=cols[n]; rows=math.ceil(v/c-1e-9); x0=xs[n]; m=0.35
    W=c+2*m; H=rows+2*m+0.25; wall=BLUE if i==0 else OTHER
    ax.add_patch(plt.Rectangle((x0,0),W,H,fc=wall,ec='none',zorder=2))
    if i==0:
        ax.add_patch(plt.Rectangle((x0+W/2-1.4,H),2.8,0.9,fc=wall,ec='none')); ax.plot([x0+W/2]*2,[H+.9,H+2.8],color=wall,lw=3,solid_capstyle='round')
    left=v
    for q in range(rows):
        for k in range(c):
            f=min(1,max(0,left)); left-=1
            wx,wy=x0+m+k+0.17,m+q+0.2
            ax.add_patch(plt.Rectangle((wx,wy),0.66,0.62,fc="white",alpha=0.16,ec='none',zorder=3))
            if f>0.02: ax.add_patch(plt.Rectangle((wx,wy),0.66*f,0.62,fc=GLOW,ec='none',zorder=4))
    assert abs(left-(v-rows*c))<1e-6
    s=f"\\${v:g} million"
    ax.text(x0+W/2 if i else -1.0,H+(3.3 if i==0 else 0.5),s,ha='center' if i else 'left',va='bottom',fontsize=24 if i==0 else 12.5,fontweight='bold',color=BLUE if i==0 else INK)
    ax.text(x0+W/2,-0.75,n,ha='center',va='top',fontsize=15 if i==0 else 12.5,fontweight='bold',color=INK)
    ax.text(x0+W/2,-1.95 if i else -2.1,sub[n],ha='center',va='top',fontsize=9.5 if i else 11,color=TEXT,linespacing=1.3)
ax.plot([-1.2,33.6],[0,0],color=INK,lw=1.4,zorder=5)
ax.set_xlim(-1.4,34.2); ax.set_ylim(-4.8,28.6)
fig.text(0.06,0.0,"")
footer(fig,"Startups based in Uzbekistan or with Uzbek founders or operations. Uzum: \\$81.5 million in shares, \\$50 million in convertible notes.\n"
 "Loans and bonds are not counted. Sources: Spot.uz; Dealroom; TechCrunch; Pivot.uz; the-tech.media. Checked 29 Dec 2026.")
fig.savefig("image.png",facecolor=BG)
