import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = [(int(r["year"]), int(r["rank"]), int(r["countries"]), int(r["score"])) for r in csv.DictReader(open("odin_uzbekistan.csv"))]
assert R[-1] == (2024, 12, 198, 83) and R[1][1] == 168
fig, ytop = poster("From near the bottom\nto 12th in the world", "Uzbekistan's rank in the Open Data Inventory, which scores how open\neach country's official statistics are. Higher is better",
                   "OPEN DATA   ·   RANKING")
ax = fig.add_axes([0.10, 0.17, 0.82, ytop - 0.06 - 0.17]); ax.set_facecolor(BG)
xs = [r[0] for r in R]; ys = [r[1] for r in R]
ax.plot(xs, ys, color=BLUE, lw=3.5, zorder=2, solid_joinstyle="round")
LBL = {2015: "last of 125", 2016: "168th", 2018: "168th of 178", 2020: "44th", 2022: "40th", 2023: "30th", 2024: "12th of 198"}
for (y, rk, n, sc) in R:
    last = y == 2024
    ax.scatter([y], [rk], s=200 if last else 90, color=BLUE if last else "white", edgecolor=BLUE, linewidth=2.5, zorder=3)
    if y not in LBL: continue
    low = rk > 100 and y != 2015
    ax.text(y, rk + (12 if low else -12), LBL[y], ha="center", va="top" if low else "bottom",
            fontsize=17 if last else 12.5, fontweight="bold" if last else "normal", color=BLUE if last else INK)
ax.set_ylim(205, -15); ax.set_xlim(2014.4, 2024.8)
ax.set_yticks([1, 50, 100, 150, 198]); ax.set_yticklabels(["1st", "50th", "100th", "150th", ""], fontsize=11, color=MUTED)
ax.set_xticks(xs); ax.set_xticklabels([str(x) for x in xs], fontsize=11.5, color=TEXT)
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(LINE); ax.tick_params(length=0); ax.grid(axis="y", color=LINE, lw=0.8); ax.set_axisbelow(True)
fig.text(0.06, 0.125, "First in Central Asia. Score: 3 points in 2015, 83 in 2024, out of 100.", fontsize=11.5, color=INK)
footer(fig, "Open Data Inventory (ODIN) by Open Data Watch; no edition for 2019 or 2021. The 2024 rise followed SIAT, the statistics portal.\n"
       "Source: National Statistics Committee (2023, 2025), citing odin.opendatawatch.com.")
fig.savefig("image.png", facecolor=BG)
