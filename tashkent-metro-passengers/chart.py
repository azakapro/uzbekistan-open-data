import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = list(csv.DictReader(open("tashkent_metro_passengers.csv")))
v = [float(r["passengers_mln"]) for r in R]; yrs = [r["year"] for r in R]
assert v[-1] == 286.8 and max(v) == v[-1]
LAB = {"2015": "~52", "2019": "79+", "2021": "100+"}
fig, ytop = poster("287 million metro rides:\na record for Tashkent", "Passengers carried by the Tashkent metro in a year, millions",
                   "CITY   ·   METRO")
ax = fig.add_axes([0.07, 0.21, 0.87, ytop - 0.05 - 0.21]); ax.set_facecolor(BG)
for i, (y, x) in enumerate(zip(yrs, v)):
    last = i == len(v) - 1
    ax.bar(i, x, width=0.66, color=BLUE if last else LIGHTBLUE, zorder=2)
    ax.text(i, x + 5, LAB.get(y, f"{x:g}"), ha="center", va="bottom", fontsize=16 if last else 12, fontweight="bold", color=BLUE if last else INK)
    ax.text(i, -6, y, ha="center", va="top", fontsize=11.5, color=TEXT)
ax.set_xlim(-0.6, len(v) - 0.4); ax.set_ylim(-22, 320); ax.axis("off")
fig.text(0.06, 0.15, "January to September 2026: 225.7 million rides, 9.7% more than a year earlier.", fontsize=11.5, color=INK)
fig.text(0.06, 0.125, "One-day record: about 1.17 million passengers in September 2026.", fontsize=11.5, color=INK)
footer(fig, "Annual figures from the National Statistics Committee as reported by Podrobno.uz (6 Mar 2026); 2016-2018 not published there.\n"
       "2026: National Statistics Committee via Kun.uz and UzDaily; daily record: Tashkent Metro via Afisha.uz (15 Sep 2026).")
fig.savefig("image.png", facecolor=BG)
