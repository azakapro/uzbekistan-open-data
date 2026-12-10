import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Oson Ish (osonish.uz), all 14,399 active vacancies read on 6 Dec 2026. region: vacancies, jobs, median "pay from" (soums)
R = [("Tashkent region", 4043, 15687, 2000000), ("Tashkent city", 2400, 14245, 2229970), ("Bukhara", 863, 12410, 3000000), ("Fergana", 1388, 11014, 2000000),
     ("Andijan", 518, 7899, 2000000), ("Syrdarya", 650, 4298, 1800000), ("Samarkand", 695, 4273, 1600000), ("Khorezm", 735, 3334, 1800000),
     ("Kashkadarya", 772, 2850, 1500000), ("Namangan", 483, 2414, 1800000), ("Jizzakh", 467, 2220, 1800000), ("Surkhandarya", 544, 1545, 1500000),
     ("Navoi", 338, 1236, 1500000), ("Karakalpakstan", 503, 934, 1700000)]
assert sum(r[1] for r in R) == 14399 and sum(r[2] for r in R) == 84359
assert [r[2] for r in R] == sorted((r[2] for r in R), reverse=True)
top3 = sum(r[2] for r in R[:3]); assert round(top3/84359*100) == 50
buk = R[2]; assert round(buk[2]/buk[1]) == 14 and max(r[3] for r in R) == buk[3]
kk = R[-1]; assert round(kk[2]/kk[1], 1) == 1.9
top5 = sum(r[2] for r in R[:5]); assert round(top5/84359*100) == 73

fig = new_poster()
header(fig, "Where the 84,359 jobs on Oson Ish are:\nthree regions hold half of them",
       "All 14,399 active vacancies on osonish.uz, the Ministry of Employment's job platform, on\n"
       "6 December 2026, by region. One vacancy can offer many jobs.",
       kicker="OSON ISH  ·  84,359 JOBS  ·  14 REGIONS", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XR, XN, XB0, XB1, XVc, XP = 0.075, 0.088, 0.290, 0.640, 0.790, 0.940
yh = 0.778
for x, t, ha in ((XN, "REGION", "left"), (XB0, "OPEN JOBS", "left"), (XVc, "VACANCIES", "right"), (XP, "PAY FROM, SOUMS", "right")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0345; ytop = 0.749
for i, (name, vac, jobs, pay) in enumerate(R):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.002), 0.910, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    ax.text(XR, y, f"{i+1}", fontsize=8.4, color=YELLOW if i < 3 else MUTED, fontweight="bold", ha="right", va="center")
    ax.text(XN, y, name, fontsize=9.6, color=CREAM, fontweight="bold", va="center")
    w = max(0.004, (XB1 - XB0 - 0.075)*jobs/R[0][2])
    ax.add_patch(FancyBboxPatch((XB0, y - 0.0065), w, 0.013, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN if i < 3 else BLUE, ec="none", zorder=3))
    ax.text(XB0 + w + 0.010, y, f"{jobs:,}", fontsize=10, color=CREAM, fontweight="bold", va="center")
    ax.text(XVc, y, f"{vac:,}", fontsize=9.0, color=TEXT, ha="right", va="center")
    ax.text(XP, y, f"{pay:,}", fontsize=9.0, color=YELLOW if pay == buk[3] else TEXT, fontweight="bold" if pay == buk[3] else "normal", ha="right", va="center")
yend = ytop - 13*rh - rh/2
ax.text(XP, yend - 0.012, "pay = median of the 'from' figure in the region's vacancies", fontsize=7.0, color=MUTED, va="center", ha="right")
facts_row(ax, yend - 0.040, [("50%", "of all the jobs are in Tashkent region,\nTashkent city and Bukhara"),
                             ("14 jobs", "in an average vacancy in Bukhara. It also\nhas the highest median pay: 3 million"),
                             ("934 jobs", "in Karakalpakstan, from 503 vacancies:\nfewer than two jobs in each")])
assert round(buk[1]/R[0][1]*100) == 21
idea_strip(fig, "Bukhara is third with a fifth of Tashkent region's vacancies: its employers post many jobs at once.\nA vacancy count alone does not show where the work is.", y=0.094, h=0.050)
footer(fig, "Source: Oson Ish (osonish.uz), job platform of the Ministry of Employment and Poverty Reduction; all 14,399 active vacancies read through the site's public list on 6 Dec 2026.\n"
            "Region = the region of the employer's branch named in the vacancy. Jobs = the number of places each vacancy states. Not adjusted for the size of each region's population.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
