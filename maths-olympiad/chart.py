import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# imo-official.org, team results of Uzbekistan (read 6 Dec 2026): year, rank, relative rank %, gold, silver, bronze, honourable mentions
D = [(2026, 42, 65.0, 0, 2, 3, 0), (2025, 27, 76.4, 0, 4, 1, 1), (2024, 43, 61.1, 0, 2, 3, 0), (2023, 49, 57.1, 0, 0, 3, 3), (2022, 50, 52.9, 0, 0, 1, 5),
     (2021, 61, 43.9, 0, 1, 1, 1), (2020, 69, 35.2, 0, 0, 0, 6), (2019, 63, 44.6, 0, 0, 1, 3), (2018, 86, 20.6, 0, 0, 0, 2), (2017, 74, 34.2, 0, 1, 0, 4),
     (2016, 77, 30.3, 0, 0, 1, 2), (2015, 58, 45.2, 0, 0, 3, 2), (2011, 66, 35.6, 0, 0, 1, 2), (2010, 26, 73.7, 0, 4, 1, 1), (2009, 42, 60.6, 0, 1, 2, 1),
     (2008, 33, 67.0, 0, 0, 4, 0), (2007, 34, 64.5, 0, 1, 3, 2), (2006, 57, 37.8, 0, 0, 2, 3), (2004, 45, 48.2, 0, 0, 3, 2), (2003, 52, 37.8, 0, 1, 1, 1),
     (2002, 48, 44.1, 0, 0, 0, 2), (2001, 27, 68.7, 0, 1, 3, 2), (2000, 38, 54.9, 0, 0, 2, 4), (1999, 59, 28.4, 0, 0, 0, 0), (1997, 67, 19.5, 0, 0, 0, 2)]
D = sorted(D)
assert len(D) == 25
S = sum(d[4] for d in D); B = sum(d[5] for d in D); G = sum(d[3] for d in D)
print("silver", S, "bronze", B, "gold", G)
by = {d[0]: d for d in D}
assert G == 0 and min(D, key=lambda d: d[1])[0] == 2010 and by[2010][1] == 26 and max(D, key=lambda d: d[1])[0] == 2018
assert by[2018][1] == 86 and by[2025][1] == 27 and by[2026][1] == 42 and by[2025][4] == 4 and by[2010][4] == 4
since22 = sum(by[y][4] + by[y][5] for y in range(2022, 2027)); assert since22 == 19
last5 = [by[y][4] + by[y][5] for y in range(2022, 2027)]; print(last5, since22, S + B)

best15 = min(by[y][1] for y in range(2011, 2027) if y in by); assert best15 == 27 and by[2001][1] == 27
RED = "#F0524F"; SILVER = "#D3DAE6"; BRONZE = "#C8763A"

fig = new_poster()
header(fig, "Uzbekistan at the maths olympiad:\nfrom 86th place to 27th in seven years",
       "Place of Uzbekistan's team at the International Mathematical Olympiad in each of the 25 years\n"
       "it took part. A taller bar means more teams finished below. The number is the place.",
       kicker="INTERNATIONAL MATHEMATICAL OLYMPIAD  ·  1997–2026", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
YEARS = list(range(1997, 2027)); X0, WT = 0.045, 0.910; W = WT/len(YEARS)
cx = lambda y: X0 + (YEARS.index(y) + 0.5)*W
# legend line
yl = 0.770
items = [(RED, "2018: 86th, the lowest place"), (GREEN, "the last five years"), (BLUE, "earlier years"), (None, "did not take part: 1998, 2005, 2012–2014")]
x = 0.045
for c, lab in items:
    if c: ax.add_patch(FancyBboxPatch((x, yl - 0.005), 0.016, 0.010, boxstyle="round,pad=0,rounding_size=0.002", fc=c, ec="none"))
    else: ax.plot([x + 0.003, x + 0.013], [yl, yl], color=DIM, lw=1.6)
    ax.text(x + 0.023, yl, lab, fontsize=7.4, color=TEXT, va="center")
    x += 0.023 + 0.0058*len(lab) + 0.030
# bars
YB, HMAX = 0.405, 0.420          # baseline, height of 100%
ax.plot([X0, X0 + WT], [YB, YB], color=LINE, lw=0.8)
for y in YEARS:
    if y in by:
        _, rank, rel, g, sv, br, hm = by[y]
        c = RED if y == 2018 else (GREEN if y >= 2022 else BLUE)
        h = HMAX*rel/100
        ax.add_patch(FancyBboxPatch((cx(y) - W*0.36, YB), W*0.72, h, boxstyle="round,pad=0,rounding_size=0.003", fc=c, ec="none", zorder=3))
        ax.text(cx(y), YB + h + 0.009, f"{rank}", fontsize=8.2 if y in (2018, 2025, 2010) else 7.4, color=CREAM, fontweight="bold", ha="center", va="center")
    else:
        ax.plot([cx(y) - W*0.16, cx(y) + W*0.16], [YB + 0.010, YB + 0.010], color=DIM, lw=1.4)
    ax.text(cx(y), YB - 0.014, "'" + str(y)[2:], fontsize=6.6, color=MUTED, ha="center", va="center")
# medal dots under each year
ym = YB - 0.036
ax.text(X0, ym, "MEDALS OF THE SIX-STUDENT TEAM", fontsize=6.8, color=MUTED, fontweight="bold", va="center")
for k, (lab, c) in enumerate((("silver", SILVER), ("bronze", BRONZE))):
    ax.scatter([0.315 + k*0.075], [ym], s=30, color=c, zorder=4); ax.text(0.326 + k*0.075, ym, lab, fontsize=7.0, color=TEXT, va="center")
yd = ym - 0.020; dy = 0.0112
for y in YEARS:
    if y not in by: continue
    meds = [SILVER]*by[y][4] + [BRONZE]*by[y][5]
    if not meds: ax.scatter([cx(y)], [yd], s=3, color="#2A3853", zorder=2)
    for k, c in enumerate(meds): ax.scatter([cx(y)], [yd - k*dy], s=34, color=c, edgecolors="none", zorder=4)
ysep = yd - 4*dy - 0.018
ax.plot([0.045, 0.955], [ysep, ysep], color=LINE, lw=0.8)
# three facts
yf = ysep - 0.022
F = [(f"{S + B} medals", f"{S} silver and {B} bronze in 25 olympiads.\nA gold medal is still to come"),
     (f"{since22} of {S + B}", "medals were won in the last five years,\n2022 to 2026"),
     ("27th in 2025", "the best place in 15 years.\nThe record is 26th, in 2010")]
for k, (big, small) in enumerate(F):
    x = 0.045 + k*0.310
    ax.text(x, yf, big, fontsize=14.5, color=YELLOW, fontweight="bold", va="top")
    ax.text(x, yf - 0.026, small, fontsize=7.5, color=TEXT, va="top", linespacing=1.35)
idea_strip(fig, "Seven years took the team from 86th place to 27th. In 2026 it finished 42nd, still ahead of 65% of the teams.", y=0.094, h=0.046)
footer(fig, "Source: International Mathematical Olympiad official site (imo-official.org), team results of Uzbekistan, read 6 Dec 2026. Bar height is IMO's relative ranking:\n"
            "the share of teams that finished below (76% in 2025, 21% in 2018).")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, ysep, yf)
