import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = [(r["category"], float(r["growth_pct_jan_nov_2026"])) for r in csv.DictReader(open("yandex_maps_card_growth_2026.csv")) if r["growth_pct_jan_nov_2026"]]
assert R[0] == ("Restaurants", 69.5)
fig, ytop = poster("70% more restaurants\non the map", "Growth in the number of places listed on Yandex Maps in Uzbekistan,\nJanuary to November 2026",
                   "BUSINESS   ·   2026")
# headline card: pickup points
y0 = ytop - 0.17
fig.patches.append(FancyBboxPatch((0.06, y0), 0.88, 0.125, boxstyle="round,pad=0,rounding_size=0.012", transform=fig.transFigure, facecolor=BLUE, edgecolor="none"))
fig.text(0.09, y0 + 0.078, "Pickup points", fontsize=16, color="white", fontweight="bold", va="center")
fig.text(0.09, y0 + 0.038, "Over 90% of the new ones are outside Tashkent", fontsize=11, color="#DCE7FA", va="center")
fig.text(0.91, y0 + 0.062, "nearly 2×", fontsize=30, color="white", fontweight="bold", va="center", ha="right")
ax = fig.add_axes([0.32, 0.20, 0.50, y0 - 0.04 - 0.20]); ax.set_facecolor(BG)
n = len(R)
for i, (c, v) in enumerate(R):
    y = n - 1 - i
    ax.barh(y, v, height=0.6, color=BLUE if i == 0 else "#9DB9EA", zorder=2)
    ax.text(-2, y, c, ha="right", va="center", fontsize=15, color=INK, fontweight="bold" if i == 0 else "normal")
    ax.text(v + 1.5, y, f"+{v:.1f}%", ha="left", va="center", fontsize=15, color=BLUE if i == 0 else INK, fontweight="bold")
ax.set_xlim(0, 85); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
fig.text(0.06, 0.135, "Fastest-growing cuisines: Chinese (more than +50%), Indian (+50%), Kazakh (+42%).", fontsize=11, color=INK)
footer(fig, "Growth in organisation listings on Yandex Maps over the first 11 months of 2026.\n"
       "Source: Yandex Maps study, reported by Kursiv Uzbekistan (18 Dec 2026).")
fig.savefig("image.png", facecolor=BG)
