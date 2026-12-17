import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
from decimal import Decimal, ROUND_HALF_UP
h1 = lambda x: str(Decimal(str(round(x, 6))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))

rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "insurers_h1_2026.csv"))))
TOTAL = 8019.7  # official H1 2026 total, NAPP table 1.1
vals = [(r["company"], float(r["total_premiums_h1_2026_bn"])) for r in rows]
vals.sort(key=lambda t: -t[1])
N = 11
named = vals[:N]
others = vals[N:]
oth_sum = sum(v for _, v in others)
items = named + [(f"{len(others)} other companies", oth_sum)]
assert abs(sum(v for _, v in vals) - TOTAL) < 1.0
top3 = sum(v for _, v in vals[:3])
assert round(top3 / TOTAL * 100, 1) == 47.8

fig, ytop = poster("Three of 35 insurers collect\nalmost half of all premiums",
                   "Insurance premiums collected in January–June 2026, billion soums.\n"
                   "Each box is one company, sized by the premiums it collected.",
                   "INSURANCE MARKET OF UZBEKISTAN   ·   FIRST HALF OF 2026")
L, B, W, H = 0.06, 0.11, 0.88, ytop - 0.13
ax = fig.add_axes([L, B, W, H]); ax.set_xlim(0, W * 8); ax.set_ylim(0, H * 10); ax.axis("off")
order = sorted(range(len(items)), key=lambda i: -items[i][1])
rects = squarify([items[i][1] for i in order], 0, 0, W * 8, H * 10)
fig.canvas.draw()
r_ = fig.canvas.get_renderer()
problems = []
for k, (x, y, w, h) in zip(order, rects):
    name, v = items[k]
    y = H * 10 - y - h  # top-left origin
    is_other = "other companies" in name
    col = GREY if is_other else (BLUE if k < 3 else LIGHTBLUE)
    tc = "white" if col == BLUE else INK
    ax.add_patch(FancyBboxPatch((x + 0.03, y + 0.03), w - 0.06, h - 0.06, boxstyle="round,pad=0,rounding_size=0.06",
                                fc=col, ec="none"))
    share = v / TOTAL * 100
    big = w * h > 4
    fs = 13 if big else 9.5
    lab = name
    t1 = ax.text(x + 0.12, y + h - 0.12, lab, fontsize=fs, color=tc, va="top", ha="left", fontweight="bold", linespacing=1.05)
    bx = ax.transData.transform([(x + w, 0)])[0][0]
    if t1.get_window_extent(r_).x1 > bx - 6 and " " in name:
        i = name.rfind(" ")
        t1.set_text(name[:i] + "\n" + name[i + 1:])
    t2 = ax.text(x + 0.12, y + 0.12, f"{v:,.0f}  ·  {h1(share)}%", fontsize=fs, color=tc, va="bottom", ha="left",
                 fontweight="bold")
    while t2.get_window_extent(r_).x1 > bx - 10 and t2.get_fontsize() > 7.5:
        t2.set_fontsize(t2.get_fontsize() - 0.25)
    # fit check
    bb_box = ax.transData.transform([(x, y), (x + w, y + h)])
    for t in (t1, t2):
        e = t.get_window_extent(r_)
        if e.x1 > bb_box[1][0] - 8 or e.y0 < bb_box[0][1] + 2 or e.y1 > bb_box[1][1] - 2:
            problems.append(name)
    e1, e2 = t1.get_window_extent(r_), t2.get_window_extent(r_)
    if e1.y0 < e2.y1 + 2:
        problems.append(name + " overlap")
print("problems:", problems)
footer(fig, "Source: National Agency of Perspective Projects, indicators of the insurance market for the first half of 2026,\n"
       "tables 2.1 and 2.2 (total premiums of general and life insurers). Total: 8,019.7 billion soums.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
