import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# IOI statistics (stats.ioinformatics.org/results/UZB and /olympiads/2026), read 6 Dec 2026.
# year: (contestants in the olympiad, [(relative rank %, award)] for Uzbekistan's team)
D = {2015: (322, [(29.50, ""), (4.97, "")]),
     2016: (308, [(19.16, ""), (12.34, ""), (10.71, ""), (8.44, "")]),
     2017: (304, [(44.41, ""), (22.37, ""), (12.83, ""), (9.87, "")]),
     2018: (335, [(33.13, ""), (19.70, ""), (15.52, ""), (8.96, "")]),
     2019: (327, [(43.43, ""), (37.31, ""), (5.20, ""), (0.92, "")]),
     2020: (343, [(15.74, ""), (13.99, ""), (11.08, ""), (1.75, "")]),
     2021: (351, [(43.30, ""), (35.61, ""), (14.25, ""), (1.14, "")]),
     2022: (349, [(41.83, "H"), (25.79, ""), (22.92, ""), (14.90, "")]),
     2023: (350, [(66.29, "B"), (53.71, "B"), (41.43, "H"), (5.71, "")]),
     2024: (353, [(53.26, "B"), (45.33, ""), (41.93, "H"), (30.31, "")]),
     2025: (330, [(82.73, "S"), (66.67, "B"), (40.30, "H"), (26.97, "")]),
     2026: (375, [(75.47, "S"), (71.47, "B"), (68.80, "B"), (68.27, "B")])}
medals = lambda y: sum(1 for _, a in D[y][1] if a in ("S", "B"))
S = sum(1 for y in D for _, a in D[y][1] if a == "S"); B = sum(1 for y in D for _, a in D[y][1] if a == "B")
assert (S, B) == (2, 7) and sum(medals(y) for y in range(2015, 2023)) == 0 and [medals(y) for y in (2023, 2024, 2025, 2026)] == [2, 1, 2, 4]
assert len(D) == 12 and all(a in ("S", "B") for _, a in D[2026][1])
best = max(r for y in D for r, _ in D[y][1]); assert best == 82.73
SILVER, BRONZE, NONE = "#D3DAE6", "#C8763A", "#3B5EA8"
COL = {"S": SILVER, "B": BRONZE, "H": NONE, "": NONE}

fig = new_poster()
header(fig, "Informatics olympiad: no medals in eight\nyears, then nine in the last four",
       "Every contestant of Uzbekistan's team at the International Olympiad in Informatics since the first\n"
       "team in 2015. Further right means more of the world's contestants were ranked below.",
       kicker="INTERNATIONAL OLYMPIAD IN INFORMATICS  ·  2015–2026", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XY, X0, X1, XM = 0.060, 0.170, 0.800, 0.940
xs = lambda p: X0 + (X1 - X0)*p/100
yh = 0.778
ax.text(XY, yh, "YEAR", fontsize=6.8, color=MUTED, fontweight="bold", va="center")
ax.text(XM, yh, "MEDALS", fontsize=6.8, color=MUTED, fontweight="bold", va="center", ha="right")
for k, (lab, c) in enumerate((("silver medal", SILVER), ("bronze medal", BRONZE), ("no medal", NONE))):
    ax.scatter([X0 + 0.006 + k*0.135], [yh], s=46, color=c, zorder=4); ax.text(X0 + 0.019 + k*0.135, yh, lab, fontsize=7.2, color=TEXT, va="center")
rh = 0.0378; ytop = 0.746
years = sorted(D)
ybot = ytop - (len(years) - 1)*rh - rh/2
for p in (0, 25, 50, 75, 100):
    ax.plot([xs(p)]*2, [ytop + rh/2 - 0.003, ybot + 0.003], color=LINE, lw=0.6, zorder=1)
    ax.text(xs(p), ybot - 0.008, {0: "last place", 25: "25%", 50: "half the field below", 75: "75%", 100: "first place"}[p], fontsize=6.6, color=MUTED, ha="center", va="top")
for i, y_ in enumerate(years):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.0025), 0.910, rh - 0.005, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    ax.text(XY, y, str(y_), fontsize=10, color=CREAM if medals(y_) else TEXT, fontweight="bold", va="center")
    prev = None; flip = 1
    for r, a in sorted(D[y_][1]):
        dy = 0.0
        if prev is not None and r - prev < 1.6: dy = 0.006*flip; flip = -flip
        prev = r
        ax.scatter([xs(r)], [y + dy], s=120 if a in ("S", "B") else 70, color=COL[a], edgecolors=PANEL, linewidths=1.2, zorder=4 if a in ("S", "B") else 3)
    n = medals(y_)
    ax.text(XM, y, f"{n}" if n else "–", fontsize=12 if n else 10, color=YELLOW if n else DIM, fontweight="bold", va="center", ha="right")
facts_row(ax, ybot - 0.050, [("2 silver, 7 bronze", "in twelve olympiads, all of them\nwon since 2023"),
                             ("4 out of 4", "in 2026: every member of the team\nwon a medal"),
                             ("Tashkent", "hosted the 2026 olympiad: 375 contestants\nfrom 92 countries and territories")])
idea_strip(fig, "Until 2022 no contestant from Uzbekistan had finished in the top half. In 2026 all four finished\nin the top third.", y=0.094, h=0.050)
footer(fig, "Source: International Olympiad in Informatics statistics (stats.ioinformatics.org), results of Uzbekistan and the 2026 olympiad page, read 6 Dec 2026. Position = share of\n"
            "contestants ranked below. In 2015 the team was two people. As host in 2026 Uzbekistan also entered a second team, which is outside the official ranking and not shown.")
out = "image.png"
top_half_before = max(r for y in range(2015, 2023) for r, _ in D[y][1]); assert top_half_before < 50
assert min(r for r, _ in D[2026][1]) > 66.6
fig.savefig(out, facecolor=BG); print(out, ybot)
