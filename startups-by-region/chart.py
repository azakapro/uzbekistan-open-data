import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Startup Base (startupbase.uz, IT Park), /api/startups/, read 6 Dec 2026: 2,583 records, 1,760 with a region in Uzbekistan.
REG = [("Tashkent city", 872, "SaaS", 156), ("Fergana", 135, "EdTech", 28), ("Karakalpakstan", 112, "EdTech", 23), ("Samarkand", 96, "SaaS", 18),
       ("Tashkent region", 93, "EdTech", 17), ("Kashkadarya", 75, "E-commerce", 12), ("Bukhara", 59, "EdTech and HealthTech", 8), ("Namangan", 59, "SaaS", 8),
       ("Andijan", 58, "EdTech", 10), ("Jizzakh", 51, "SaaS", 13), ("Khorezm", 48, "EdTech", 12), ("Surkhandarya", 35, "EdTech", 8),
       ("Navoi", 34, "EdTech", 9), ("Syrdarya", 33, "EdTech", 7)]
TOTAL = sum(r[1] for r in REG); assert TOTAL == 1760
OUT = TOTAL - REG[0][1]; assert OUT == 888 and OUT > REG[0][1] and f"{OUT/TOTAL*100:.1f}" == "50.5"
T_IND = {"SaaS": 156, "EdTech": 101, "AI & ML": 82}; O_IND = {"EdTech": 163, "SaaS": 116, "HealthTech & MedTech": 87, "AgriTech": 53}
T_IDEA, O_IDEA = 156, 337; assert round(T_IDEA/872*100) == 18 and round(O_IDEA/OUT*100) == 38
T_MEM, O_MEM = 145, 92; assert T_MEM + O_MEM == 237
assert [r[1] for r in REG] == sorted((r[1] for r in REG), reverse=True)
edtech_first = sum(1 for r in REG[1:] if r[2].startswith("EdTech")); assert edtech_first == 9

fig = new_poster()
header(fig, "Half of Uzbekistan's startups are\noutside Tashkent: 888 against 872",
       "All 1,760 startups from Uzbekistan in the Startup Base registry of IT Park on 6 December 2026,\n"
       "counted by the region they registered with, and the field most of them work in.",
       kicker="STARTUP BASE  ·  1,760 STARTUPS  ·  14 REGIONS", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XR, XN, XB0, XB1, XF, XV = 0.075, 0.088, 0.290, 0.600, 0.690, 0.940
yh = 0.778
for x, t, ha in ((XN, "REGION", "left"), (XB0, "STARTUPS", "left"), (XF, "MOST COMMON FIELD", "left")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0345; ytop = 0.749
for i, (name, n, fld, fn) in enumerate(REG):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.002), 0.910, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    ax.text(XR, y, f"{i+1}", fontsize=8.4, color=YELLOW if i == 0 else MUTED, fontweight="bold", ha="right", va="center")
    ax.text(XN, y, name, fontsize=9.6, color=CREAM, fontweight="bold", va="center")
    w = max(0.004, (XB1 - XB0 - 0.05)*n/REG[0][1])
    ax.add_patch(FancyBboxPatch((XB0, y - 0.0065), w, 0.013, boxstyle="round,pad=0,rounding_size=0.003", fc=YELLOW if i == 0 else GREEN, ec="none", zorder=3))
    ax.text(XB0 + w + 0.010, y, f"{n}", fontsize=10, color=CREAM, fontweight="bold", va="center")
    ax.text(XF, y, f"{fld}: {fn}", fontsize=8.2, color=TEXT, va="center")
yend = ytop - 13*rh - rh/2
ax.text(0.045, yend - 0.012, "■", fontsize=7, color=YELLOW, va="center"); ax.text(0.060, yend - 0.012, f"Tashkent city: {REG[0][1]}", fontsize=7.4, color=TEXT, va="center")
ax.text(0.220, yend - 0.012, "■", fontsize=7, color=GREEN, va="center"); ax.text(0.235, yend - 0.012, f"the thirteen other regions: {OUT}", fontsize=7.4, color=TEXT, va="center")
facts_row(ax, yend - 0.040, [("EdTech", "is the most common field outside Tashkent:\n163 startups. In Tashkent it is SaaS: 156"),
                             ("112", "startups in Karakalpakstan: third after\nTashkent city and Fergana"),
                             ("38%", "outside Tashkent say they are at the idea\nstage. In Tashkent: 18%")])
idea_strip(fig, "The registry counts more startups in the regions than in the capital. More of them are still ideas,\nand most often they are about education.", y=0.094, h=0.050)
footer(fig, "Source: Startup Base (startupbase.uz), the startup registry of IT Park, read 6 Dec 2026. Region, field and stage are what each startup entered itself. The registry also holds\n"
            "823 records from other countries or with no region; they are not counted. In Bukhara two fields share first place with 8 startups each.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yend)
