import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = [(r["country"], int(r["visitors_jan_nov_2026"]), float(r["growth_multiple_vs_2025"])) for r in csv.DictReader(open("tourists_long_haul_2026.csv"))]
assert abs(477.7/250.5 - 1.9) < 0.02   # China cross-check vs Jan-Nov 2025 (stat.uz 250.5k)
TOTAL = 1.19
fig, ytop = poster("Visitors from far away\nare growing fastest", "Foreign tourist visits to Uzbekistan, January to November 2026,\ncompared with the same months of 2025",
                   "TOURISM   ·   2026")
ax = fig.add_axes([0.25, 0.20, 0.55, ytop - 0.05 - 0.20]); ax.set_facecolor(BG)
n = len(R)
for i, (c, v, g) in enumerate(R):
    y = n - 1 - i
    ax.barh(y, g - 1, left=1, height=0.62, color=BLUE, zorder=2)
    ax.text(0.985, y, c, ha="right", va="center", fontsize=15, color=INK, fontweight="bold" if i == 0 else "normal")
    ax.text(g + 0.02, y, f"{g:.1f}×", ha="left", va="center", fontsize=15, color=BLUE, fontweight="bold")
    vt = f"{v/1000:.1f}k visits" if v < 100000 else f"{v/1000:.0f}k visits"
    ax.text(g + 0.02, y - 0.36, vt, ha="left", va="center", fontsize=9.5, color=MUTED)
ax.axvline(TOTAL, color=INK, lw=1.4, ls=(0, (3, 3)), zorder=3)
ax.text(TOTAL + 0.01, n - 0.35, "All visitors 1.19×", ha="left", va="bottom", fontsize=11, color=INK)
ax.set_xlim(1, 2.1); ax.set_ylim(-0.8, n - 0.1); ax.axis("off")
fig.text(0.06, 0.135, "12.77 million visits in 11 months, up 19%. Most come from Kyrgyzstan, Kazakhstan and Tajikistan.", fontsize=11, color=INK)
footer(fig, "1.9× = 1.9 times the 2025 figure. The biggest markets (Kyrgyzstan, Kazakhstan, Tajikistan, Russia) grew under 1.3×.\n"
       "Source: National Statistics Committee via Spot.uz (15 Dec 2026); China 2025 check: stat.uz, Jan-Nov 2025.")
fig.savefig("image.png", facecolor=BG)
