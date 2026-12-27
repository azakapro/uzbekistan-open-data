import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = list(csv.DictReader(open("it_park_employees.csv")))
v = [int(r["employees"]) for r in R]
assert v[0] == 2523 and v[-1] == 60000 and round(v[-1] / v[0]) == 24
LAB = {"6000": "6,000+", "26000": "26,000+", "60000": "60,000+"}
fig, ytop = poster("IT Park jobs: from 2,500\nto 60,000", "People working at IT Park resident companies",
                   "TECH   ·   IT PARK")
ax = fig.add_axes([0.07, 0.22, 0.87, ytop - 0.05 - 0.22]); ax.set_facecolor(BG)
n = len(v)
for i, (r, x) in enumerate(zip(R, v)):
    last = i == n - 1
    ax.bar(i, x, width=0.66, color=BLUE if last else LIGHTBLUE, zorder=2)
    ax.text(i, x + 900, LAB.get(str(x), f"{x:,}"), ha="center", va="bottom", fontsize=17 if last else 11.5, fontweight="bold", color=BLUE if last else INK)
    ax.text(i, -1500, r["label"].replace(" ", "\n"), ha="center", va="top", fontsize=11, color=TEXT, linespacing=1.15)
ax.text(0, 64000, "×24", ha="left", va="top", fontsize=30, fontweight="bold", color=BLUE)
ax.text(0, 57500, "since 2017", ha="left", va="top", fontsize=11.5, color=TEXT)
ax.set_xlim(-0.6, n - 0.4); ax.set_ylim(-7000, 66000); ax.axis("off")
fig.text(0.06, 0.16, "Companies in IT Park: 523 at the end of 2021, more than 4,200 now.", fontsize=12, color=INK)
fig.text(0.06, 0.133, "Their revenue: \\$22 million in 2017, \\$2.8 billion in 2025.", fontsize=12, color=INK)
footer(fig, "Counts as published by IT Park at each date; no figures found for the end of 2024 and 2025, so they are not shown.\n"
       "Sources: IT Park results of 2020, 2021 and 2023 (it-park.uz); Daryo (Nov 2022); Ministry of Digital Technologies (gov.uz).")
fig.savefig("image.png", facecolor=BG)
