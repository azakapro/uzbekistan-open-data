import sys, math; sys.path.insert(0, ".")
from poster import *
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Circle
from matplotlib.path import Path
from collections import Counter

st = [l.strip().split("|") for l in open("local_file")]
assert len(st) == 50 and Counter(s[1] for s in st) == {"C": 17, "U": 11, "Y": 8, "R": 14}
polys = {}
for l in open("local_file"):
    k, s = l.strip().split(":")
    polys[k] = [((int(a.split(",")[0]) + 690000)/1e4, (int(a.split(",")[1]) + 410000)/1e4) for a in s.split()]
KX = math.cos(math.radians(41.3)); KM = 111.32
P = {k: np.array([(x*KX*KM, y*KM) for x, y in v]) for k, v in polys.items()}
S = np.array([(float(s[2])*KX*KM, float(s[3])*KM) for s in st])
R = 0.8
cov = {}; area = {}
for k, p in P.items():
    x0, y0 = p.min(0); x1, y1 = p.max(0)
    gx, gy = np.meshgrid(np.arange(x0, x1, 0.05), np.arange(y0, y1, 0.05)); pts = np.c_[gx.ravel(), gy.ravel()]
    pts = pts[Path(p).contains_points(pts)]
    d = np.sqrt(((pts[:, None, :] - S[None, :, :])**2).sum(2)).min(1)
    area[k] = len(pts)*0.0025; cov[k] = (d <= R).sum()*0.0025/area[k]*100
city = sum(cov[k]*area[k] for k in cov)/sum(area.values())
print({k: round(v, 1) for k, v in cov.items()}, round(city, 1), round(sum(area.values()), 1))
assert round(city) == 18 and round(cov["Uchtepa"]) == 0 and max(cov, key=cov.get) == "Mirobod" and round(cov["Mirobod"]) == 34
assert round(cov["Chilonzor"]) == 34 or round(cov["Chilonzor"]) == 33
assert 430 < sum(area.values()) < 440

def pole(xy):
    path = Path(xy); x0, y0 = xy.min(0); x1, y1 = xy.max(0)
    gx, gy = np.meshgrid(np.linspace(x0, x1, 90), np.linspace(y0, y1, 90)); pts = np.c_[gx.ravel(), gy.ravel()]; pts = pts[path.contains_points(pts)]
    A = xy[:-1]; B = xy[1:]; d = B - A; L = (d**2).sum(1); best = None
    for p in pts:
        t = np.clip(((p - A)*d).sum(1)/L, 0, 1); q = A + d*t[:, None] - p
        dist = np.sqrt((q[:, 0]/1.3)**2 + q[:, 1]**2).min()
        if best is None or dist > best[0]: best = (dist, p)
    return best

fig = new_poster()
header(fig, "How much of Tashkent is within\n800 metres of a metro station",
       "All 50 stations of the Tashkent metro with an 800 m circle around each one, about a 10-minute walk.\n"
       "The number in each district is the share of its territory inside the circles.",
       kicker="TASHKENT METRO  ·  50 STATIONS  ·  71 KM", title_size=27)
ax = fig.add_axes([0.03, 0.150, 0.94, 0.625]); ax.set_facecolor(BG); ax.set_zorder(5)
for k, p in P.items():
    ax.add_patch(MPoly(p, closed=True, fc=hexmix("#18222F", "#2B3F59", min(1, cov[k]/35)), ec=BG, lw=2.2, joinstyle="round", zorder=1))
LC = {"C": "#F0524F", "U": "#4C8DF6", "Y": "#34C76F", "R": "#C084FC"}
clipper = None
for (x, y), s in zip(S, st):
    ax.add_patch(Circle((x, y), R, fc=LC[s[1]], ec="none", alpha=0.20, zorder=2))
for (x, y), s in zip(S, st):
    ax.scatter([x], [y], s=30, color=LC[s[1]], edgecolors=BG, linewidths=0.8, zorder=4)
import matplotlib.patheffects as pe
for k, p in P.items():
    r, (X, Y) = pole(p); sc = min(1.0, max(0.66, r/2.3))
    zero = round(cov[k]) == 0
    tc = YELLOW if zero else WHITE
    kw = dict(ha="center", va="center", zorder=6, path_effects=[pe.withStroke(linewidth=2.2, foreground="#101826")])
    ax.text(X, Y + 0.75*sc, k, fontsize=8.4*sc, color=tc, fontweight="bold", **kw)
    ax.text(X, Y - 0.55*sc, f"{cov[k]:.0f}%", fontsize=19*sc, color=tc, fontweight="bold", **kw)
xs = np.concatenate([p[:, 0] for p in P.values()]); ys = np.concatenate([p[:, 1] for p in P.values()])
ax.set_xlim(xs.min() - 0.4, xs.max() + 0.4); ax.set_ylim(ys.min() - 0.4, ys.max() + 0.4); ax.set_aspect(1); ax.axis("off")
# legend
lx, ly = 0.660, 0.262
for i, (code, name, n) in enumerate([("C", "Chilonzor line", 17), ("U", "Oʻzbekiston line", 11), ("Y", "Yunusobod line", 8), ("R", "Circle line (elevated)", 14)]):
    fig.text(lx + 0.018, ly - i*0.019, f"{name}  ·  {n}", fontsize=7.6, color=TEXT, va="center", zorder=10)
    fig.patches.append(plt.Circle((lx + 0.004, ly - i*0.019), 0.0045, transform=fig.transFigure, fc=LC[code], ec="none", zorder=10))
idea_strip(fig, "82% of the city's territory is farther than 800 m from the nearest station. Uchtepa has no station at all.", y=0.094, h=0.046)
footer(fig, "Stations and district borders: OpenStreetMap contributors, read 5 Dec 2026 (50 stations, the same number the metro reports). Distances are straight lines, so real walks\n"
            "are longer. Shares are of territory, not of residents: parks, industrial zones and the airport count too. City average: 18%.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
