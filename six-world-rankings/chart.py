import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# place, out of (None if not stated), field, measure, source/date
R = [(7, 206, "Chess", "average rating of the ten best players", "FIDE, December 2026"),
     (13, None, "Summer Olympics", "medal table of the Paris 2024 Games: 8 gold, 2 silver, 3 bronze", "IOC, 2024"),
     (39, 348, "Wikipedia", "number of articles in the Uzbek-language Wikipedia", "Wikimedia, 6 Dec 2026"),
     (40, 197, "Competitive programming", "Codeforces country rating", "Codeforces, 6 Dec 2026"),
     (42, None, "Maths olympiad", "team place at the International Mathematical Olympiad 2026", "IMO, 2026"),
     (60, 211, "Football", "FIFA men's world ranking", "FIFA, November 2026")]
assert [r[0] for r in R] == sorted(r[0] for r in R) and len(R) == 6
assert sum(1 for r in R if r[0] <= 40) == 4 and 8 + 2 + 3 == 13

fig = new_poster()
header(fig, "Where Uzbekistan stands in the world:\nsix rankings on one page",
       "Six open international rankings, each read from its official source. The number is Uzbekistan's\n"
       "place; the line shows where that is among the first hundred.",
       kicker="SIX WORLD RANKINGS  ·  FROM 7TH TO 60TH", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
top, rh = 0.722, 0.0905
X0, X1 = 0.300, 0.940
xs = lambda v: X0 + (v - 1)/99*(X1 - X0)
for i, (pl, of, field, meas, src) in enumerate(R):
    y = top - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.005), 0.910, rh - 0.010, boxstyle="round,pad=0,rounding_size=0.008", fc=PANEL, ec="none", zorder=0))
    c = GREEN if pl <= 13 else (BLUE if pl <= 42 else ORANGE)
    ax.text(0.150, y + 0.004, f"{pl}", fontsize=30, color=c, fontweight="bold", va="center", ha="right")
    ax.text(0.156, y - 0.011, "th" if pl not in (42,) else "nd", fontsize=9, color=c, fontweight="bold", va="center")
    ax.text(0.300, y + 0.024, field, fontsize=12.5, color=CREAM, fontweight="bold", va="center")
    ax.text(0.940, y + 0.024, src + (f"  ·  of {of}" if of else ""), fontsize=7.6, color=MUTED, va="center", ha="right")
    ax.plot([X0, X1], [y - 0.004, y - 0.004], color="#2A3853", lw=3, solid_capstyle="round", zorder=2)
    ax.scatter([xs(pl)], [y - 0.004], s=150, color=c, edgecolors=PANEL, linewidths=2, zorder=4)
    ax.text(X0, y - 0.027, meas, fontsize=7.8, color=MUTED, va="center")
y = top - 6*rh + 0.022
for t in (1, 25, 50, 75, 100):
    ax.text(xs(t), y, f"{t}{'st' if t == 1 else 'th'}", fontsize=7, color=DIM, ha="center", va="center")
idea_strip(fig, "Chess is the one field where Uzbekistan is in the world's top ten. In four of the six it is in the top 40.", y=0.094, h=0.046)
footer(fig, "Sources: FIDE federation ranking (December 2026); official medal table of the Paris 2024 Olympic Games; Wikimedia statistics of all 348 Wikipedias (6 Dec 2026);\n"
            "Codeforces country rating (6 Dec 2026); imo-official.org team results 2026; FIFA men's ranking, November 2026 (60th of 211; next list in March 2027).")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
