import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "opensignal_uzbekistan_march_2026.csv"))))
ops = ["Ucell", "UZTELECOM", "Beeline", "Mobiuz"]
names = {"Ucell": "Ucell", "UZTELECOM": "Uzmobile", "Beeline": "Beeline", "Mobiuz": "Mobiuz"}
sub = {"UZTELECOM": "Uztelecom"}
heads = {"Download speed": "Download\nMbps", "Upload speed": "Upload\nMbps", "Video experience": "Video\n0–100",
         "Games experience": "Games\n0–100", "Coverage experience": "Coverage\n0–10", "Time on network": "Signal\n% of time",
         "Consistent quality": "Steady\n% of tests", "Reliability experience": "Reliable\n100–1000"}
wins = {o: sum(1 for r in rows if r["winner"] == o) for o in ops}
assert wins == {"Ucell": 3, "UZTELECOM": 2, "Beeline": 2, "Mobiuz": 0}

fig, ytop = poster("No mobile network in\nUzbekistan wins at\neverything",
                   "Opensignal's ratings of the four operators on eight measures. Blue: the winner.\n"
                   "Light blue: a shared win. Measured by users' phones, October to December 2025.",
                   "MOBILE NETWORKS IN UZBEKISTAN   ·   WHO WINS WHAT")
x0, lab_w = 0.06, 0.17
cw = (0.94 - x0 - lab_w) / len(rows)
top = ytop - 0.05
hh, rh = 0.075, 0.118
for j, r in enumerate(rows):
    cx = x0 + lab_w + j * cw + cw / 2
    fig.text(cx, top - hh / 2, heads[r["measure"]], fontsize=10.5, color=MUTED, ha="center", va="center", linespacing=1.3)
for i, o in enumerate(ops):
    y = top - hh - i * rh
    fig.text(x0, y - rh / 2 + (0.018 if o in sub else 0.006), names[o], fontsize=17, color=INK, fontweight="bold", va="center")
    if o in sub:
        fig.text(x0, y - rh / 2 - 0.012, sub[o], fontsize=10, color=MUTED, va="center")
    w = wins[o]
    fig.text(x0, y - rh / 2 - (0.04 if o in sub else 0.024), f"{w} win{'s' if w != 1 else ''}" if w else "1 shared win",
             fontsize=11, color=BLUE, va="center", fontweight="bold")
    fig.add_artist(plt.Line2D([x0, 0.94], [y, y], transform=fig.transFigure, color=LINE, lw=1.2))
    for j, r in enumerate(rows):
        cx = x0 + lab_w + j * cw + cw / 2; cy = y - rh / 2
        win = r["winner"] == o; joint = r["winner"].startswith("All")
        if win or joint:
            fig.add_artist(FancyBboxPatch((cx - cw * 0.42, cy - rh * 0.32), cw * 0.84, rh * 0.64,
                           boxstyle="round,pad=0,rounding_size=0.01", transform=fig.transFigure,
                           fc=BLUE if win else LIGHTBLUE, ec="none"))
        fig.text(cx, cy, r[o], fontsize=16, color="white" if win else INK, ha="center", va="center",
                 fontweight="bold" if (win or joint) else "normal")
yb = top - hh - len(ops) * rh
fig.add_artist(plt.Line2D([x0, 0.94], [yb, yb], transform=fig.transFigure, color=LINE, lw=1.2))
footer(fig, "Source: Opensignal, Uzbekistan Mobile Network Experience Report, March 2026 (insights.opensignal.com), data collected\n"
       "1 October – 29 December 2025. Winners are Opensignal's awards, which allow for statistical ties. Uzmobile is the\n"
       "mobile brand of Uztelecom (UZTELECOM in the report).")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
print("ok")
