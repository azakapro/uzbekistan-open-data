import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
from matplotlib.patches import Circle
chev, adm, byd, cobalt = 73.7, 12.1, 11.0, 26.3
other = round(100 - chev - adm - byd, 1)
shares = [("Chevrolet Cobalt", cobalt), ("Other Chevrolet", round(chev - cobalt, 1)), ("ADM Jizzakh brands", adm), ("BYD", byd), ("Others", other)]
fl = [int(s) for _, s in shares]; rem = sorted(range(5), key=lambda i: -(shares[i][1] - fl[i]))
for i in rem[:100 - sum(fl)]: fl[i] += 1
assert sum(fl) == 100 and fl == [26, 48, 12, 11, 3], fl
COL = [BLUE, GREY, "#9C9585", INK, "#E6E1D6"]
fig, ytop = poster("Every fourth new car\nis a Cobalt", "100 new cars sold in Uzbekistan in January–November 2026, by make",
                   "LIFE   ·   CARS")
ax = fig.add_axes([0.06, 0.13, 0.60, ytop - 0.04 - 0.13]); ax.set_xlim(0, 10); ax.set_ylim(10.4, -0.2); ax.axis("off")
def car(x, y, c):
    ax.add_patch(FancyBboxPatch((x + 0.10, y + 0.38), 0.80, 0.26, boxstyle="round,pad=0,rounding_size=0.08", fc=c, ec="none"))
    ax.add_patch(FancyBboxPatch((x + 0.27, y + 0.22), 0.44, 0.22, boxstyle="round,pad=0,rounding_size=0.08", fc=c, ec="none"))
    for wx in (x + 0.30, x + 0.70): ax.add_patch(Circle((wx, y + 0.66), 0.085, fc="#3A3A38" if c != INK else "#8A857B", ec=BG, lw=1.2))
groups = []; k = 0
for g, n in enumerate(fl):
    start = k
    for _ in range(n):
        r, cc = divmod(k, 10); car(cc, r, COL[g]); k += 1
    groups.append((start, k - 1))
lab = [("Chevrolet Cobalt", "26", "more than 93,000 cars"), ("Other Chevrolet", "48", "Damas, Tracker, Onix…"),
       ("ADM Global", "12", "Kia, Haval and others"), ("BYD", "11", "up from 5.6 a year earlier"), ("Others", "3", "")]
y = ytop - 0.08
for g, (name, num, sub) in enumerate(lab):
    fig.patches.append(FancyBboxPatch((0.695, y - 0.006), 0.022, 0.022, boxstyle="round,pad=0,rounding_size=0.004", transform=fig.transFigure,
                                      fc=COL[g], ec=LINE if g == 4 else "none"))
    fig.text(0.73, y + 0.005, num, fontsize=30 if g == 0 else 22, fontweight="bold", color=BLUE if g == 0 else INK, va="center")
    fig.text(0.695, y - 0.030, name, fontsize=13, color=INK, va="center", fontweight="bold" if g == 0 else "normal")
    if sub: fig.text(0.695, y - 0.052, sub, fontsize=10.5, color=MUTED, va="center")
    y -= 0.125 if g == 0 else 0.11
footer(fig, "Shares of 353,518 new cars sold in Jan–Nov 2026: Chevrolet 73.7% (Cobalt 26.3%), ADM Global 12.1%, BYD 11.0% (+5.4 points on 2025).\n"
       "Source: Automotive Business Association of Uzbekistan (ABA), November 2026 review, from distributors' data.")
fig.savefig("image.png", facecolor=BG)
print(fl)
