import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Oson Ish (osonish.uz), all active vacancies read through /api/v1/vacancies (status=2) on 6 Dec 2026
POSTINGS, JOBS, EMPLOYERS, TITLES = 14399, 84359, 6909, 1795
# profession (site classifier, translated), postings, jobs, median "pay from" in soums, sewing?
TOP = [("Garment sewer", 247, 8989, 2000000, True),
       ("Auxiliary worker", 552, 5292, 2000000, False),
       ("Sewer", 97, 4427, 2000000, True),
       ("Unskilled worker, building sites", 77, 3659, 2500000, False),
       ("Stoker (boiler rooms)", 754, 3524, 1360000, False),
       ("Spinner", 44, 2089, 2100000, False),
       ("Concrete worker", 77, 1652, 3000000, False),
       ("Sewer, other goods", 62, 1593, 2000000, True),
       ("General labourer", 102, 1519, 2000000, False),
       ("Packer", 104, 1502, 2400000, False)]
assert [t[2] for t in TOP] == sorted((t[2] for t in TOP), reverse=True) and len(TOP) == 10
SEW = sum(t[2] for t in TOP if t[4]); assert SEW == 15009 and round(SEW/JOBS*100) == 18 and SEW/JOBS > 1/6
TOP10 = sum(t[2] for t in TOP); assert TOP10 == 34246 and round(TOP10/JOBS*100) == 41
PRIV_POST, PRIV_JOBS, STATE_POST, STATE_JOBS = 6048, 69502, 8349, 14855
assert PRIV_POST + STATE_POST + 2 == POSTINGS and PRIV_JOBS + STATE_JOBS + 2 == JOBS
assert round(PRIV_JOBS/JOBS*100) == 82 and round(STATE_POST/POSTINGS*100) == 58 and round(STATE_JOBS/JOBS*100) == 18
EXP = {"none": (8845, 60852), "<1": (2517, 11603), "1-3": (2109, 8381), "3-5": (581, 2114), "5+": (347, 1409)}
assert sum(v[0] for v in EXP.values()) == POSTINGS and sum(v[1] for v in EXP.values()) == JOBS and round(EXP["none"][1]/JOBS*100) == 72
MED_FROM, MED_TO, WITH_FROM = 2000000, 3000000, POSTINGS - 2206
assert WITH_FROM == 12193
STATE_ONE = 6575; assert STATE_ONE/STATE_POST > 0.75      # state vacancies that offer exactly one job

fig = new_poster()
header(fig, "84,359 open jobs on Oson Ish:\nevery sixth is at a sewing machine",
       "I read all 14,399 active vacancies on osonish.uz, the Ministry of Employment's job platform,\n"
       "on 6 December 2026. One vacancy can offer many jobs. The ten professions with the most jobs:",
       kicker="OSON ISH  ·  14,399 VACANCIES  ·  6,909 EMPLOYERS", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XN, XB0, XB1, XJ, XP, XS = 0.060, 0.395, 0.628, 0.712, 0.800, 0.940     # name, bar start, bar max end, jobs (right), postings (right), pay (right)
yh = 0.778
for x, t, ha in ((XN, "PROFESSION", "left"), (XB0, "OPEN JOBS", "left"), (XP, "VACANCIES", "right"), (XS, "PAY FROM, SOUMS", "right")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0418; ytop = 0.744
mx = TOP[0][2]
for i, (name, post, jobs, pay, sew) in enumerate(TOP):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.0025), 0.910, rh - 0.005, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    c = GREEN if sew else BLUE
    ax.text(XN, y, name, fontsize=9.3, color=CREAM, fontweight="bold", va="center")
    bw = (XB1 - XB0)*jobs/mx
    ax.add_patch(FancyBboxPatch((XB0, y - 0.0075), bw, 0.015, boxstyle="round,pad=0,rounding_size=0.004", fc=c, ec="none", zorder=3))
    ax.text(XJ, y, f"{jobs:,}", fontsize=10.2, color=CREAM, fontweight="bold", ha="right", va="center")
    ax.text(XP, y, f"{post:,}", fontsize=9.0, color=TEXT, ha="right", va="center")
    ax.text(XS, y, f"{pay:,}", fontsize=9.0, color=TEXT, ha="right", va="center")
yt = ytop - 10*rh - 0.004
ax.plot([0.045, 0.955], [yt + rh/2, yt + rh/2], color=LINE, lw=0.8)
ax.text(XN, yt, f"All {TITLES:,} professions", fontsize=9.3, color=CREAM, fontweight="bold", va="center")
ax.text(XJ, yt, f"{JOBS:,}", fontsize=10.2, color=YELLOW, fontweight="bold", ha="right", va="center")
ax.text(XP, yt, f"{POSTINGS:,}", fontsize=9.0, color=YELLOW, fontweight="bold", ha="right", va="center")
ax.text(XS, yt, f"{MED_FROM:,}", fontsize=9.0, color=YELLOW, fontweight="bold", ha="right", va="center")
# legend under the table
yl = yt - 0.034
ax.add_patch(FancyBboxPatch((XN, yl - 0.005), 0.022, 0.010, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN, ec="none"))
ax.text(XN + 0.030, yl, f"three sewing professions: {SEW:,} jobs, {round(SEW/JOBS*100)}% of all", fontsize=7.6, color=TEXT, va="center")
ax.text(XS, yl, "pay = median of the 'from' figure in the vacancies", fontsize=7.0, color=MUTED, va="center", ha="right")
# three facts
yf = yl - 0.040
F = [(f"{round(PRIV_JOBS/JOBS*100)}%", "of the jobs are offered by\nprivate companies"),
     (f"{round(EXP['none'][1]/JOBS*100)}%", "of the jobs ask for no\nwork experience"),
     ("2 to 3 million", "soums a month: the median pay\nrange, 'from' and 'to'")]
for k, (big, small) in enumerate(F):
    x = 0.045 + k*0.310
    ax.text(x, yf, big, fontsize=14.5, color=YELLOW, fontweight="bold", va="top")
    ax.text(x, yf - 0.026, small, fontsize=7.5, color=TEXT, va="top", linespacing=1.35)
idea_strip(fig, f"State institutions write {round(STATE_POST/POSTINGS*100)}% of the vacancies, mostly one job at a time. Private firms, led by textile\nand construction, offer {round(PRIV_JOBS/JOBS*100)}% of the jobs.", y=0.094, h=0.050)
footer(fig, "Source: Oson Ish (osonish.uz), job platform of the Ministry of Employment and Poverty Reduction; all 14,399 active vacancies read through the site's public list on 6 Dec 2026.\n"
            "Their stated jobs add up to 84,359, the number on the site's front page. Professions as in the site's classifier. Pay median: the 12,193 vacancies that state a figure.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yt, yl, yf)
