import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# English Wikipedia page views by people, monthly Jan-Nov 2026 (Wikimedia REST API, read 6 Dec 2026).
# Cities and towns of Uzbekistan as typed in Wikidata (all 721 place articles with 8+ language versions were read).
R = [("Tashkent", [39899,35982,42303,49970,44512,58790,38795,42688,44506,41473,36189]),
     ("Samarkand", [34541,31265,40460,38551,39161,38380,35477,45128,51422,42632,32520]),
     ("Bukhara", [17683,15478,20051,17509,19668,18864,20058,18755,19953,18536,15664]),
     ("Khiva", [6040,5238,6091,7359,10006,7665,6804,7331,7893,7805,5136]),
     ("Andijan", [5373,4373,6098,4776,6226,4685,4576,5362,5351,4301,3677]),
     ("Fergana", [3751,3224,3671,3460,3617,4122,3535,3671,4608,3964,3358]),
     ("Shahrisabz", [3496,3197,3888,3172,2934,2383,2436,3346,3759,3762,2877]),
     ("Nukus", [3313,2677,2883,3358,3330,3301,2963,3118,3238,3068,2521]),
     ("Kokand", [2673,2351,2613,2494,3036,2934,2542,2714,2698,2483,2083]),
     ("Termez", [2619,2025,2777,2449,2321,2543,2328,2319,2403,2159,2008]),
     ("Namangan", [2617,1900,2306,2147,2336,2652,2022,1985,1965,1802,1590]),
     ("Urgench", [2233,1799,2038,2182,2109,2065,1929,2089,2182,1970,1722]),
     ("Qarshi", [1758,1496,1838,1737,1833,2439,1985,1820,1826,2648,1683]),
     ("Jizzakh", [1141,930,1150,1076,1394,2193,1203,1080,1167,1104,856]),
     ("Moynaq", [1255,805,1625,1135,1104,1012,1204,1918,1210,1092,921])]
TOT = [475107, 429537, 202219, 77368, 54798, 40981, 35250, 33770, 28621, 25951, 23322, 22318, 21063, 13294, 13281]
assert [sum(r[1]) for r in R] == TOT and TOT == sorted(TOT, reverse=True)
ALL15 = sum(TOT); assert ALL15 == 1496880
top3 = sum(TOT[:3]); assert round(top3/ALL15*100) == 74
assert round(TOT[1]/TOT[0]*100) == 90
ARAL, GUR, REG = 541642, 59234, 49634
assert ARAL > TOT[0] and TOT[3] > max(TOT[4:])
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
peak = [MON[r[1].index(max(r[1]))] for r in R]

fig = new_poster()
header(fig, "Which cities of Uzbekistan the world\nreads about on Wikipedia",
       "English Wikipedia, page views of each city's article from January to November 2026.\n"
       "The fifteen most-read cities and towns. The small bars show the eleven months, one by one.",
       kicker="WIKIPEDIA  ·  PAGE VIEWS  ·  JANUARY–NOVEMBER 2026", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XR, XN, XB0, XB1, XS0, XS1, XP, XV = 0.075, 0.088, 0.250, 0.520, 0.560, 0.740, 0.765, 0.940
yh = 0.778
for x, t, ha in ((XN, "CITY", "left"), (XB0, "PAGE VIEWS", "left"), (XS0, "JAN TO NOV", "left"), (XP, "PEAK", "left")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0327; ytop = 0.750; bw = (XS1 - XS0)/11
for i, ((name, m), tot, pk) in enumerate(zip(R, TOT, peak)):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.002), 0.910, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    ax.text(XR, y, f"{i+1}", fontsize=8.4, color=YELLOW if i < 3 else MUTED, fontweight="bold", ha="right", va="center")
    ax.text(XN, y, name, fontsize=9.6, color=CREAM, fontweight="bold", va="center")
    ax.add_patch(FancyBboxPatch((XB0, y - 0.006), max(0.004, (XB1 - XB0 - 0.075)*tot/TOT[0]), 0.012, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN if i < 3 else BLUE, ec="none", zorder=3))
    ax.text(XB0 + max(0.004, (XB1 - XB0 - 0.075)*tot/TOT[0]) + 0.010, y, f"{tot:,}", fontsize=9.6, color=CREAM, fontweight="bold", va="center")
    mx = max(m); h0 = 0.0215
    for k, v in enumerate(m):
        ax.add_patch(plt.Rectangle((XS0 + k*bw + bw*0.14, y - h0/2), bw*0.72, max(0.0012, h0*v/mx), fc=YELLOW if v == mx else "#3B5EA8", ec="none", zorder=3))
    ax.text(XP, y, pk, fontsize=7.8, color=TEXT, va="center")
yend = ytop - 14*rh - rh/2
facts_row(ax, yend - 0.022, [("90%", "Samarkand's views as a share of Tashkent's:\n429,537 against 475,107"),
                             ("Khiva is 4th", "ahead of Andijan, Fergana, Namangan\nand the other regional centres"),
                             ("541,642", "views of the Aral Sea article:\nmore than any city of the country")])
idea_strip(fig, "Tashkent, Samarkand and Bukhara take three of every four views. Khiva, in fourth place,\nis read more than every regional centre below it.", y=0.094, h=0.050)
footer(fig, "Source: Wikimedia pageviews API, English Wikipedia, views by people (not bots), 1 Jan to 30 Nov 2026, read 6 Dec 2026. Cities and towns as typed in Wikidata; all 721 place\n"
            "articles about Uzbekistan with eight or more language versions were read. Each row's small bars have their own scale; yellow is the peak month.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, peak)
