import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = list(csv.DictReader(open("startup_stages_by_industry.csv")))
ST = [("idea", "Idea"), ("pre_seed", "Pre-seed"), ("seed", "Seed"), ("pre_series_a", "Pre-\nSeries A"), ("series_a", "Series A"), ("series_b_plus", "Series B+")]
N = {k: sum(int(r[k]) for r in R) for k, _ in ST}; TOT = sum(int(r["startups"]) for r in R)
seedplus = N["seed"] + N["pre_series_a"] + N["series_a"] + N["series_b_plus"]
assert TOT == 1880 and seedplus == 422
fig, ytop = poster("1 in 5 startups\nhas reached Seed", "1,880 startups from Uzbekistan by the stage they report.\nEach dot is one startup",
                   "STARTUPS   ·   STAGES")
W, GAP = 15, 4                      # dots per column row, gap between columns (in dots)
rows_max = -(-max(N.values()) // W)
ax = fig.add_axes([0.06, 0.19, 0.88, ytop - 0.03 - 0.19]); ax.axis("off")
X, Y, C = [], [], []
for i, (k, lab) in enumerate(ST):
    hot = i >= 2; x0 = i * (W + GAP); n = N[k]
    for j in range(n):
        r, c = divmod(j, W); X.append(x0 + c); Y.append(r); C.append(BLUE if hot else GREY)
    top = (n - 1) // W
    ax.text(x0 + (W - 1) / 2, top + 1.6, f"{n:,}", ha="center", va="bottom", fontsize=17, fontweight="bold", color=BLUE if hot else INK)
    ax.text(x0 + (W - 1) / 2, -2.2, lab, ha="center", va="top", fontsize=11.5, color=INK, linespacing=1.1)
ax.scatter(X, Y, s=11, c=C, marker="o", linewidths=0)
# bracket over the Seed-or-later columns
xa, xb = 2 * (W + GAP) - 0.5, 5 * (W + GAP) + W - 0.5; yb = 31
ax.plot([xa, xa, xb, xb], [yb - 1.2, yb, yb, yb - 1.2], color=BLUE, lw=1.6)
ax.text((xa + xb) / 2, yb + 1.2, f"{seedplus} at Seed or later", ha="center", va="bottom", fontsize=17, fontweight="bold", color=BLUE)
ax.set_xlim(-1, 6 * W + 5 * GAP); ax.set_ylim(-6, rows_max + 5); ax.set_aspect("equal", adjustable="datalim")
fig.text(0.06, 0.135, "Furthest along: SaaS has 83 startups at Seed or later, EdTech 77, AI & ML 35.", fontsize=12, color=INK)
footer(fig, "Source: Startup Base (startupbase.uz), IT Park's national registry, read 25 Dec 2026: 2,711 startups, 1,880 with a region in Uzbekistan.\n"
       "Stage is chosen by the founders and not checked; 13 startups give no stage.")
fig.savefig("image.png", facecolor=BG)
