import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Read 6 Dec 2026. App Store: iTunes search API, country=uz. Google Play: details page JSON-LD, gl=uz.
# operator, app, App Store rating, count, Play rating, count, Play installs
A = [("Ucell", "Ucell", 4.5936, 13745, 4.675, 114201, "5M+"),
     ("Beeline", "hambi", 4.35916, 9720, 4.313, 575494, "10M+"),
     ("Humans", "HUMANS.uz", 4.67966, 18346, 4.379, 139941, "5M+"),
     ("Mobiuz", "Mobiuz", 2.94191, 241, 4.180, 46072, "5M+"),
     ("Uztelecom", "My Uztelecom", 4.64547, 16089, 3.979, 39605, "10M+")]
PERF = ("Perfectum", 3.66667, 9, 3.5, 36)
rows = sorted([dict(op=o, app=a, ar=ar, an=an, gr=gr, gn=gn, n=an + gn, c=(ar*an + gr*gn)/(an + gn), inst=i) for o, a, ar, an, gr, gn, i in A], key=lambda r: -r["c"])
tot = sum(r["n"] for r in rows)
print([(r["op"], round(r["c"], 3), r["n"]) for r in rows], tot)
assert [r["op"] for r in rows] == ["Ucell", "Humans", "Beeline", "Mobiuz", "Uztelecom"]
assert tot == 973454 and round(rows[2]["n"]/tot*100) == 60
uzt = [r for r in rows if r["op"] == "Uztelecom"][0]; mob = [r for r in rows if r["op"] == "Mobiuz"][0]
assert f"{uzt['ar']:.2f}" == "4.65" and f"{uzt['gr']:.2f}" == "3.98" and f"{mob['ar']:.2f}" == "2.94" and f"{mob['gr']:.2f}" == "4.18"
assert f"{rows[0]['c']:.2f}" == "4.67" and f"{rows[-1]['c']:.2f}" == "4.17" and f"{rows[3]['c']:.2f}" == "4.17"

fig = new_poster()
header(fig, "Which mobile operator has the app\nits users like most",
       "The apps of Uzbekistan's five big mobile operators, rated by their own users on the App Store\n"
       "and Google Play, 6 December 2026. Combined rating, weighted by the number of ratings.",
       kicker="5 OPERATORS  ·  973,454 RATINGS", title_size=27)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
top, rh = 0.700, 0.090
X0, X1, LO, HI = 0.400, 0.760, 2.9, 5.0
xs = lambda v: X0 + (v - LO)/(HI - LO)*(X1 - X0)
hy = top + rh/2 + 0.014
ax.scatter([X0 + 0.004], [hy], s=40, facecolors="none", edgecolors=BLUE, linewidths=1.5); ax.text(X0 + 0.018, hy, "App Store", fontsize=7.4, color=BLUE, fontweight="bold", va="center")
ax.scatter([X0 + 0.130], [hy], s=40, color=GREEN); ax.text(X0 + 0.144, hy, "Google Play", fontsize=7.4, color=GREEN, fontweight="bold", va="center")
ax.text(0.862, hy, "RATING", fontsize=7, color=DIM, fontweight="bold", va="center", ha="right")
ax.text(0.940, hy, "RATINGS", fontsize=7, color=DIM, fontweight="bold", va="center", ha="right")
for t in (3.0, 3.5, 4.0, 4.5, 5.0):
    ax.plot([xs(t)]*2, [top + rh/2 - 0.005, top - 4*rh - rh/2 + 0.005], color=LINE, lw=0.6, zorder=1)
    ax.text(xs(t), top - 4*rh - rh/2 - 0.004, f"{t:.1f}", fontsize=7, color=DIM, ha="center", va="top")
for i, r in enumerate(rows):
    y = top - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.005), 0.910, rh - 0.010, boxstyle="round,pad=0,rounding_size=0.008", fc=PANEL, ec="none", zorder=0))
    ax.text(0.085, y, f"{i+1}", fontsize=13, color=YELLOW if i == 0 else MUTED, fontweight="bold", va="center", ha="right")
    ax.text(0.102, y + 0.010, r["op"], fontsize=15, color=CREAM, fontweight="bold", va="center")
    ax.text(0.102, y - 0.017, f'app: {r["app"]}', fontsize=8, color=MUTED, va="center")
    ax.plot([xs(r["ar"]), xs(r["gr"])], [y, y], color="#3A4A68", lw=2.6, zorder=2, solid_capstyle="round")
    ax.scatter([xs(r["ar"])], [y], s=90, facecolors=PANEL, edgecolors=BLUE, linewidths=2.0, zorder=3)
    ax.scatter([xs(r["gr"])], [y], s=90, color=GREEN, zorder=4)
    ax.text(0.862, y, f'{r["c"]:.2f}', fontsize=17, color=CREAM, fontweight="bold", va="center", ha="right")
    ax.text(0.940, y, f'{r["n"]/1000:.0f}k', fontsize=9.6, color=MUTED, va="center", ha="right")
yb = top - 4*rh - rh/2 - 0.040
assert abs(mob['ar'] - mob['gr']) > abs(uzt['ar'] - uzt['gr']) and all(abs(r['ar'] - r['gr']) <= abs(mob['ar'] - mob['gr']) for r in rows)
facts_row(ax, yb, [("4.67", "Ucell: the highest combined\nrating of the five"),
                   ("60%", "of all the ratings belong to one app,\nBeeline's hambi"),
                   ("2.94 and 4.18", "Mobiuz on the App Store and on\nGoogle Play: the widest gap")])
idea_strip(fig, "iPhone and Android users can rate the same operator very differently. The sixth operator, Perfectum,\nhas only 45 ratings in both stores, too few to rank.", y=0.094, h=0.050)
footer(fig, "Sources: App Store (Uzbekistan storefront) and Google Play pages of each operator's own app, read 6 Dec 2026. One app per operator: its main self-service app.\n"
            "Mobiuz and Uztelecom are both 4.17 after rounding; Mobiuz is ahead in the third decimal.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
