import os, sys
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
from life_expectancy import LE

G = {k: round(v[1] - v[3], 1) for k, v in LE.items()}
reg = sorted([k for k in LE if k != "Uzbekistan"], key=lambda k: -G[k])
assert G["Uzbekistan"] == 2.9 and G["Tashkent region"] == 4.2 and G["Karakalpakstan"] == 1.0 and all(G[k] > 0 for k in reg)

fig, ytop = poster("Women outlive men in\nevery region of Uzbekistan",
                   "Life expectancy at birth in 2025, years. Grey dot: men. Blue dot: women.\n"
                   "Regions sorted by the gap between them, shown on the right.",
                   "LIFE EXPECTANCY IN UZBEKISTAN   ·   2025, BY REGION")
ax = fig.add_axes([0.06, 0.115, 0.88, ytop - 0.14]); ax.set_xlim(0, 1); ax.axis("off")
rows = ["Uzbekistan"] + reg; n = len(rows); ax.set_ylim(n - 0.4, -1.0)
X0, X1, LO, HI = 0.30, 0.84, 72.5, 82.5
xp = lambda v: X0 + (v - LO) / (HI - LO) * (X1 - X0)
ax.text(1.0, -0.75, "GAP", fontsize=9, color=MUTED, fontweight="bold", ha="right")
for i, k in enumerate(rows):
    w, m = LE[k][1], LE[k][3]
    if k == "Uzbekistan":
        ax.add_patch(FancyBboxPatch((-0.005, i - 0.45), 1.01, 0.9, boxstyle="round,pad=0,rounding_size=0.01", fc="#EFEBE1", ec="none", zorder=0))
    ax.text(0.0, i, "Uzbekistan, total" if k == "Uzbekistan" else k, fontsize=12, color=INK,
            fontweight="bold" if k == "Uzbekistan" else "normal", va="center")
    ax.plot([xp(m), xp(w)], [i, i], color=GREY, lw=3, zorder=1, solid_capstyle="round")
    ax.scatter([xp(m)], [i], s=110, color="#8A8F99", zorder=3, lw=0)
    ax.scatter([xp(w)], [i], s=110, color=BLUE, zorder=3, lw=0)
    ax.text(xp(m) - 0.014, i, f"{m:.1f}", fontsize=10.5, color=TEXT, ha="right", va="center")
    ax.text(xp(w) + 0.014, i, f"{w:.1f}", fontsize=10.5, color=BLUE, ha="left", va="center", fontweight="bold")
    ax.text(1.0, i, f"+{G[k]:.1f}", fontsize=12.5, color=INK, fontweight="bold", ha="right", va="center")
footer(fig, "Source: National Statistics Committee, open data (SIAT), life expectancy at birth, women (dataset 2839) and men (2840),\n"
       "revised series after the 2026 census, updated 12 November 2026. Deaths are counted at the registered address.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG); print("ok")
