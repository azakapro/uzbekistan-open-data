import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
from matplotlib.patches import Circle
import matplotlib.patches as matplotlib_patches
R = {r["group"]: (float(r["thousand_people"]), float(r["share_pct"])) for r in csv.DictReader(open("census_2026_broad_age_groups.csv"))}
b, w, a = R["Below working age"], R["Working age"], R["Above working age"]
assert abs(b[0] + w[0] + a[0] - R["Total"][0]) < 0.2 and round(b[0] / a[0], 1) == 2.6
N = [32, 56, 12]; assert sum(N) == 100
fig, ytop = poster("One in three people in\nUzbekistan is under 16", "100 people, as counted by the 2026 census, by age group.\nBelow working age means 0 to 15 years old",
                   "PEOPLE   ·   CENSUS 2026")
ax = fig.add_axes([0.06, 0.24, 0.56, ytop - 0.04 - 0.24]); ax.set_xlim(0, 10); ax.set_ylim(10.3, -0.3); ax.axis("off"); ax.set_aspect("equal")
cols = [BLUE] * N[0] + [LIGHTBLUE] * N[1] + [GREY] * N[2]
for i, c in enumerate(cols):
    r, k = divmod(i, 10)
    ax.add_patch(Circle((k + 0.5, r + 0.5), 0.40, color=c))
lx = 0.67; items = [("Below working age", BLUE, b), ("Working age", LIGHTBLUE, w), ("Above working age", GREY, a)]
yy = ytop - 0.07
for (lab, c, (t, s)), n in zip(items, N):
    fig.add_artist(matplotlib_patches.Ellipse((lx + 0.011, yy + 0.007), 0.022, 0.0176, transform=fig.transFigure, facecolor=c, edgecolor="none"))
    fig.text(lx + 0.034, yy + 0.007, f"{n}", fontsize=26, fontweight="bold", color=BLUE if c == BLUE else INK, va="center")
    fig.text(lx + 0.034, yy - 0.025, lab, fontsize=11.5, color=INK, va="center")
    fig.text(lx + 0.034, yy - 0.045, f"{t/1000:.1f} million", fontsize=10.5, color=MUTED, va="center")
    yy -= 0.13
fig.text(0.06, 0.17, "For every person above working age, 2.6 are below it.", fontsize=12.5, color=INK)
fig.text(0.06, 0.143, "The largest age group in the census is 0–4.", fontsize=12.5, color=INK)
footer(fig, "2026 Population and Agricultural Census, final data: 39,047,300 usual residents on 15 January 2026.\n"
       "Shares 32.0% / 55.7% / 12.3%. Source: National Statistics Committee, census press release, 13 November 2026.")
fig.savefig("image.png", facecolor=BG)
