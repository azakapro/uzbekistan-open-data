import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import TOTAL, REG
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

for i in range(6): assert abs(sum(r[i+1] for r in REG) - TOTAL[i]) < 0.01
rows = sorted([(r[0], r[5], r[2], r[5]/r[2]*100) for r in REG], key=lambda t: -t[3])
assert len(rows) == 14 and rows[0][0] == "Tashkent city" and round(rows[0][3]) == 148 and [r[0] for r in rows[1:3]] == ["Bukhara", "Khorezm"]
assert sum(1 for r in rows if r[3] > 100) == 1 and round(rows[-1][3]) == 27
T = dict((r[0], r) for r in REG)["Tashkent city"]
assert round(T[5]/TOTAL[4]*100) == 56 and round(T[2]/TOTAL[1]*100) == 29
rest = (TOTAL[4] - T[5])/(TOTAL[1] - T[2])*100; assert round(rest) == 48
assert round(TOTAL[4]/TOTAL[1]*100) == 78 and round(TOTAL[4]/1000) == 195 and round(TOTAL[1]/1000) == 251

fig = new_poster()
header(fig, "Only in Tashkent do people keep more\nin the bank than they owe it",
       "For every 100 soums people owe the banks, how many soums they keep there in deposits.\n"
       "All 14 regions, 1 November 2026. The line marks 100: savings equal to debt.",
       kicker="PEOPLE'S DEPOSITS 195 TRILLION  ·  PEOPLE'S LOANS 251 TRILLION", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
top, rh = 0.742, 0.0392
X0, X1, VMAX = 0.330, 0.770, 150
xs = lambda v: X0 + v/VMAX*(X1 - X0)
hy = top + 0.030
ax.text(0.045, hy, "REGION", fontsize=6.6, color=DIM, fontweight="bold", va="center")
ax.text(0.300, hy, "SAVED PER 100 OWED", fontsize=6.6, color=DIM, fontweight="bold", va="center", ha="right")
ax.text(0.862, hy, "DEPOSITS", fontsize=6.6, color=GREEN, fontweight="bold", va="center", ha="right")
ax.text(0.955, hy, "LOANS", fontsize=6.6, color=ORANGE, fontweight="bold", va="center", ha="right")
ax.text(0.955, hy - 0.012, "trillion soums", fontsize=5.8, color=DIM, va="center", ha="right")
ax.plot([xs(100)]*2, [top + 0.022, top - 13*rh - 0.020], color=CREAM, lw=1.0, ls=(0, (3, 3)), zorder=6)
ax.text(xs(100), top - 13*rh - 0.030, "100", fontsize=7, color=CREAM, ha="center", va="top", fontweight="bold")
for i, (name, dep, loan, ratio) in enumerate(rows):
    y = top - i*rh
    lead = ratio > 100
    c = GREEN if lead else hexmix("#2B4B7A", "#4C8DF6", min(1, ratio/100))
    ax.add_patch(FancyBboxPatch((X0, y - 0.011), xs(ratio) - X0, 0.022, boxstyle="round,pad=0,rounding_size=0.005", fc=c, ec="none", zorder=3))
    ax.text(0.045, y, name, fontsize=10.6, color=CREAM if lead else TEXT, fontweight="bold", va="center")
    ax.text(0.300, y, f"{ratio:.0f}", fontsize=15, color=GREEN if lead else CREAM, fontweight="bold", va="center", ha="right")
    ax.text(0.862, y, f"{dep/1000:.1f}", fontsize=9, color="#BFEFD2", va="center", ha="right")
    ax.text(0.955, y, f"{loan/1000:.1f}", fontsize=9, color="#F8CDA6", va="center", ha="right")
idea_strip(fig, "Tashkent city holds 56% of all household deposits but 29% of household loans. In the other 13 regions\npeople have saved 48 soums for every 100 they owe.", y=0.094, h=0.050)
footer(fig, "Source: Central Bank of Uzbekistan, Information on total loans and total deposits of banking system by regions as of November 1, 2026 (published 26 Nov 2026):\n"
            "deposits of individuals ÷ loans to individuals. Bank deposits and bank loans only; cash, gold and loans from microfinance organisations are not counted.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
