import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *
from decimal import Decimal, ROUND_HALF_UP
hu = lambda x: str(Decimal(str(round(x, 6))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
rows = {r["nqaae_id"]: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tashkent_universities_staff_2026.csv")))}
PICK = {"312200400": "Medical University", "200845944": "National University", "206480731": "Moscow State (Russia)",
        "301249598": "Turin Polytechnic (Italy)", "302913673": "Inha (Korea)", "204065852": "Westminster (UK)",
        "305648748": "Bucheon (Korea)", "300777608": "MDIS (Singapore)",
        "308709154": "New Uzbekistan University", "201059323": "TUIT (IT University)", "200541524": "UWED (Diplomacy)",
        "201122349": "Law University", "306210969": "Central Asian University", "305652539": "Kimyo International",
        "300444942": "Gubkin Oil and Gas (Russia)", "201618330": "Plekhanov Economics (Russia)",
        "306488384": "Amity (India)", "207323710": "Ajou (Korea)"}
items = []
for i, name in PICK.items():
    r = rows[i]; s = int(r["students"])
    items.append((name, int(r["teachers"]) / s * 1000, int(r["teachers_with_phd_or_dsc"]) / s * 1000))
items.sort(key=lambda x: -x[2])
BOLD = set()
for i, rr_ in [("300777608", 641), ("308709154", 20)]:
    r = rows[i]; assert round(int(r["students"]) / int(r["teachers_with_phd_or_dsc"])) == rr_
assert len(items) == 18 and hu(items[0][2]) == "50.3" and hu(items[-1][2]) == "1.6"
fig, ytop = poster("1 PhD teacher per 20 students.\nOr per 641",
                   "Teachers per 1,000 students, 18 of Tashkent's 98 universities, 2026",
                   "UNIVERSITIES IN TASHKENT   ·   WHO TEACHES")
ly = ytop - 0.035
fig.patches.append(FancyBboxPatch((0.06, ly - 0.006), 0.022, 0.012, boxstyle="square,pad=0", facecolor=BLUE, edgecolor="none", transform=fig.transFigure))
fig.text(0.088, ly, "With a PhD or DSc", fontsize=12.5, color=INK, va="center", fontweight="bold")
fig.patches.append(FancyBboxPatch((0.32, ly - 0.006), 0.022, 0.012, boxstyle="square,pad=0", facecolor=GREY, edgecolor="none", transform=fig.transFigure))
fig.text(0.348, ly, "All teachers", fontsize=12.5, color=INK, va="center")
ax = fig.add_axes([0.06, 0.11, 0.88, ytop - 0.075 - 0.11]); ax.set_facecolor(BG)
n = len(items); lab_w = 0.34
for k, (name, t, d) in enumerate(items):
    y = n - 1 - k
    ax.text(-1.5, y, name, fontsize=12.5, color=INK, va="center", ha="right", fontweight="bold" if name in BOLD else "normal")
    ax.barh(y, t, height=0.66, color=GREY, edgecolor="none")
    ax.barh(y, d, height=0.66, color=BLUE, edgecolor="none")
    ax.text(t + 2, y, hu(d), fontsize=13.5, color=BLUE, fontweight="bold", va="center")
ax.set_xlim(-1.5, 112); ax.set_ylim(-0.6, n - 0.4); ax.axis("off")
pos = ax.get_position(); ax.set_position([0.06 + lab_w * 0.88, pos.y0, 0.88 * (1 - lab_w), pos.height])
footer(fig, "Source: National Agency for Quality Assurance in Education (nqaae.uz). Students June 2026, teachers May 2026.\n"
       "Includes professor and docent titles. Unrecognised foreign degrees may be missing.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
for x in items: print(x[0], hu(x[1]), hu(x[2]))
