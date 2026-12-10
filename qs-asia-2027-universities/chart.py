import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# QS World University Rankings: Asia 2027 (published 4 Nov 2026). name, 2027 rank, 2026 rank (top 10 only), in Tashkent city?
TOP = [("TIIAME National Research University", 113, 103, True), ("National University of Uzbekistan", 196, 180, True),
       ("Samarkand State University", 215, 307, False), ("Tashkent State University of Economics", 255, 274, True),
       ("Tashkent State Technical University", 281, 301, True), ("Namangan State Technical University", 469, "951–1000", False),
       ("Tashkent University of Information Technologies", 549, 557, True), ("Tashkent State Transport University", 553, 602, True),
       ("National Pedagogical University of Uzbekistan", 578, 588, True), ("Urgench State University", 590, 632, False)]
BANDS = [("761–800", [("Karshi State University", False), ("Tashkent State Agrarian University", False), ("Navoi State University of Mining and Technologies", False)]),
         ("801–900", [("Bukhara State University", False), ("Fergana State Technical University", False), ("Fergana State University", False)]),
         ("951–1000", [("Jizzakh Polytechnic University", False), ("Karakalpak State University", False), ("Tashkent State University of Oriental Studies", True)]),
         ("1001–1100", [("Andijan State University", False), ("Central Asian University", True), ("Jizzakh State Pedagogical University", False), ("Uzbekistan State World Languages University", True)]),
         ("1101–1200", [("Gulistan State University", False), ("Namangan State University", False), ("Samarkand Institute of Economics and Service", False), ("Tashkent Institute of Textile and Light Industry", True)]),
         ("1201–1300", [("Samarkand State University of Architecture and Construction", False), ("Termez State University", False)]),
         ("1301–1400", [("Bukhara State Technical University", False), ("Chirchik State Pedagogical University", False), ("Kimyo International University in Tashkent", True)]),
         ("1401–1500", [("Alfraganus University", True), ("Navoi State University", False), ("Tashkent University of Applied Sciences", True)]),
         ("1501+", [("Bukhara State Pedagogical Institute", False), ("Shahrisabz State Pedagogical Institute", False), ("Termez State University of Engineering and Agrotechnologies", False)])]
rest = [u for b, us in BANDS for u in us]
assert len(TOP) == 10 and len(rest) == 28 and len(TOP) + len(rest) == 38
assert sum(1 for t in TOP if t[1] <= 200) == 2 and sum(1 for t in TOP if t[1] <= 500) == 6
assert 10 + sum(len(us) for b, us in BANDS[:3]) == 19                      # top 1000
tash = sum(1 for t in TOP if t[3]) + sum(1 for u in rest if u[1]); assert tash == 14 and 38 - tash == 24
assert 307 - 215 == 92 and 113 - 103 == 10 and 196 - 180 == 16 and 602 - 553 == 49 and 632 - 590 == 42
up = [t for t in TOP if isinstance(t[2], int) and t[2] > t[1]]; down = [t for t in TOP if isinstance(t[2], int) and t[2] < t[1]]
assert len(up) == 7 and len(down) == 2

fig = new_poster()
header(fig, "38 universities from Uzbekistan\nin QS Asia 2027: who rose, who fell",
       "The ranking covers 1,722 universities in Asia. Uzbekistan has 38 in it, 15 of them for the first time.\n"
       "Top 10 with last year's place, then the other 28 by band.",
       kicker="QS ASIA 2027  ·  38 UNIVERSITIES  ·  15 NEW", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
top, rh = 0.752, 0.0292
for i, (name, r27, r26, tk) in enumerate(TOP):
    y = top - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.002), 0.910, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none"))
    ax.text(0.118, y, f"{r27}", fontsize=15, color=CREAM, fontweight="bold", va="center", ha="right")
    ax.text(0.135, y, name, fontsize=9.6, color=TEXT, fontweight="bold", va="center")
    if isinstance(r26, int):
        d = r26 - r27
        c = GREEN if d > 0 else ORANGE
        ax.text(0.945, y, f"{'▲' if d > 0 else '▼'} {abs(d)}", fontsize=10.5, color=c, fontweight="bold", va="center", ha="right")
        ax.text(0.845, y, f"was {r26}", fontsize=7.6, color=MUTED, va="center", ha="right")
    else:
        ax.text(0.945, y, "▲ 480+", fontsize=10.5, color=GREEN, fontweight="bold", va="center", ha="right")
        ax.text(0.845, y, f"was {r26}", fontsize=7.6, color=MUTED, va="center", ha="right")
assert 951 - 469 == 482
R = fig.canvas.get_renderer(); W = fig.get_size_inches()[0]*fig.dpi
y = top - 10*rh - 0.012
fig.text(0.045, y, "THE OTHER 28, BY PLACE IN ASIA", fontsize=7.4, color=DIM, fontweight="bold", va="center")
y -= 0.026; rowh = 0.0252; padx = 0.008; gapx = 0.006
x = 0.045
for band, us in BANDS:
    items = [(band, None)] + us
    for n, tk in items:
        lab = tk is None
        t = fig.text(0, 0, n, fontsize=7.6 if lab else 7.6, color=YELLOW if lab else "#D3E4FB", fontweight="bold" if lab else "semibold", va="center", zorder=8)
        w = t.get_window_extent(R).width/W + (0.004 if lab else 2*padx)
        if x + w > 0.955 or (lab and x + w + 0.12 > 0.955):
            x = 0.045; y -= rowh
        if not lab:
            fig.add_artist(FancyBboxPatch((x, y - rowh*0.39), w, rowh*0.78, boxstyle="round,pad=0,rounding_size=0.004", fc="#111F36", ec="#27477A", lw=0.7, transform=fig.transFigure, zorder=6))
            t.set_position((x + padx, y - 0.0003))
        else:
            t.set_position((x, y - 0.0003))
        x += w + gapx
print("end y", y)
idea_strip(fig, "24 of the 38 are outside Tashkent city. The two biggest climbers in the top 10 are both regional:\nNamangan State Technical and Samarkand State.", y=0.094, h=0.050)
footer(fig, "Source: QS World University Rankings: Asia 2027, published 4 Nov 2026 (topuniversities.com); places for Uzbekistan as reported by gazeta.uz and talimxabarlari.uz.\n"
            "Places below 760 are published as bands. Last year's places are shown only where they were reported (top 10). This is the Asia ranking, not the world one.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
