import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = [(r["country"], float(r["ecosystem_growth_pct_apr2025_apr2026"])) for r in csv.DictReader(open("startupblink_fastest_growing_2026.csv"))]
assert R[0] == ("Uzbekistan", 227.3) and len(R) == 10
AVG = 10.3
fig, ytop = poster("The world's fastest-growing\nstartup country", "Growth of each country's startup ecosystem score in the StartupBlink index,\nApril 2025 to April 2026: the ten fastest",
                   "STARTUPS   ·   GLOBAL INDEX")
ax = fig.add_axes([0.33, 0.20, 0.54, ytop - 0.04 - 0.20]); ax.set_facecolor(BG)
n = len(R)
for i, (c, v) in enumerate(R):
    y = n - 1 - i; hot = i == 0
    ax.barh(y, v, height=0.64, color=BLUE if hot else GREY, zorder=2)
    ax.text(-4, y, c, ha="right", va="center", fontsize=15 if hot else 12.5, color=INK, fontweight="bold" if hot else "normal")
    ax.text(v + 4, y, f"+{v:.1f}%" if hot else f"+{v:.0f}%", ha="left", va="center", fontsize=17 if hot else 12.5, color=BLUE if hot else INK, fontweight="bold")
ax.axvline(AVG, color=INK, lw=1.2, ls=(0, (3, 3)), zorder=1)
ax.text(AVG + 3, -0.95, "World average +10%", ha="left", va="center", fontsize=10.5, color=INK)
ax.set_xlim(0, 270); ax.set_ylim(-1.4, n - 0.4); ax.axis("off")
fig.text(0.06, 0.135, "Uzbekistan's rank: 111th in 2023, 98th in 2025, 79th in 2026. Named Country of the Year.", fontsize=11, color=INK)
footer(fig, "Growth is the rise in each country's total ecosystem score in StartupBlink's Global Startup Ecosystem Index 2026.\n"
       "Sources: StartupBlink blog and awards (2026); Ministry of Digital Technologies (gov.uz, 19 May 2026).")
fig.savefig("image.png", facecolor=BG)
