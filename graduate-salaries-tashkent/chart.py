import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
rows = {r["nqaae_id"]: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tashkent_graduates_bsi_2026.csv")))}
PICK = {"302913673": "Inha (Korea)", "204065852": "Westminster (UK)", "200541524": "UWED (Diplomacy)",
        "200794448": "Economics University", "201059323": "TUIT (IT University)", "300777608": "MDIS (Singapore)",
        "306528659": "Webster (US)", "201122349": "Law University", "306210969": "Central Asian University",
        "201250751": "Technical University", "207323710": "Ajou (Korea)", "200845944": "National University",
        "305652539": "Kimyo International", "201669664": "World Languages University", "308709154": "New Uzbekistan University", "312200400": "Medical University",
        "201354108": "Pedagogical University", "309533058": "Nordic University", "303958664": "Uzbek Language University"}
items = []
for i, name in PICK.items():
    r = rows[i]; assert int(r["graduates"]) >= 100, r
    items.append((name, float(r["avg_monthly_salary_mln_soum"])))
items.sort(key=lambda x: -x[1])
assert items[0] == ("Inha (Korea)", 12.6) and items[-1] == ("Uzbek Language University", 3.6) and round(12.6 / 3.6, 1) == 3.5
fig, ytop = poster("Some graduates earn\n3.5 times more than others",
                   "Average monthly salary in the first year after graduating, million soums",
                   "UNIVERSITIES IN TASHKENT   ·   AFTER GRADUATION")
ax = fig.add_axes([0.06, 0.11, 0.88, ytop - 0.04 - 0.11]); ax.set_facecolor(BG)
n = len(items); lab_w = 0.34
for k, (name, v) in enumerate(items):
    y = n - 1 - k
    ax.text(-0.15, y, name, fontsize=12.5, color=INK, va="center", ha="right")
    ax.barh(y, v, height=0.66, color=BLUE, edgecolor="none")
    ax.text(v + 0.2, y, f"{v:.1f}", fontsize=13.5, color=BLUE, fontweight="bold", va="center")
ax.set_xlim(-0.15, 14.5); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
pos = ax.get_position(); ax.set_position([0.06 + lab_w * 0.88, pos.y0, 0.88 * (1 - lab_w), pos.height])
footer(fig, "Source: National Agency for Quality Assurance in Education, Graduate Quality Index (bsi.nqaae.uz), 2025 graduates,\n"
       "salaries July 2025 – June 2026. Officially registered salaries only. Universities with at least 100 graduates.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
for x in items: print(x)
