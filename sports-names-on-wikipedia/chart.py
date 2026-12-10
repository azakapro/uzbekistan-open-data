import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# English Wikipedia page views (agent=user), monthly, Jan-Nov 2026; Wikimedia REST API read 6 Dec 2026.
# People: Wikidata citizens of Uzbekistan (1,255 with an English article) with a sport occupation,
# minus those whose "country for sport" names only other countries.
R = [("Tatiana Malinina", "figure skating", [39261,785122,46933,11006,5340,3456,3192,2936,2640,3051,19951], "Winter Olympics"),
     ("Roman Skorniakov", "figure skating", [29880,647298,42888,9319,4337,2709,2398,2158,1971,2095,13624], "Winter Olympics"),
     ("Javokhir Sindarov", "chess", [13627,10400,19013,246675,28374,27658,16428,18402,32665,24034,105095], "Candidates Tournament"),
     ("Abdukodir Khusanov", "football", [57187,45808,56838,65514,61591,129301,31800,30639,25817,18211,15384], "World Cup"),
     ("Eldor Shomurodov", "football", [10650,9625,9171,12462,17736,97710,15564,11607,10562,7198,7501], "World Cup"),
     ("Ilgiz Tantashev", "football referee", [53,1,1,1248,754,18004,126644,1015,906,1098,515], "World Cup"),
     ("Bogdan Guskov", "mixed martial arts", [5043,3500,8616,13207,5834,5834,76053,7984,4219,4746,12062], ""),
     ("Kamilla Rakhimova", "tennis", [22825,5480,16642,2220,5257,33953,5569,14603,16832,14660,1488], ""),
     ("Abbosbek Fayzullaev", "football", [2655,2223,2257,3236,5525,100843,9267,3744,3567,2334,2095], "World Cup"),
     ("Nodirbek Abdusattorov", "chess", [9484,9813,8225,26038,7165,7292,4000,4306,15586,12375,11235], ""),
     ("Nursulton Ruziboev", "mixed martial arts", [1089,1286,2275,1657,2530,11398,9089,12457,32042,3622,2271], ""),
     ("Israil Madrimov", "boxing", [10263,8574,5664,6118,5735,7131,6505,5756,7121,4794,4545], ""),
     ("Oksana Chusovitina", "gymnastics", [3492,8937,3636,2564,4054,4734,4040,5189,18725,8806,2952], ""),
     ("Bakhodir Jalolov", "boxing", [3924,4327,3859,5206,12597,4670,3853,6220,4759,13064,4090], ""),
     ("Polina Kudermetova", "tennis", [14895,1408,3366,2950,3191,5002,13909,3675,2438,8201,2908], "")]
TOT = [922888, 758677, 542371, 538090, 209786, 150239, 147098, 139529, 137746, 115519, 79716, 72206, 67129, 66569, 61943]
assert [sum(r[2]) for r in R] == TOT and TOT == sorted(TOT, reverse=True) and all(len(r[2]) == 11 for r in R)
MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
peak = [MON[r[2].index(max(r[2]))] for r in R]
assert peak[:6] == ["Feb", "Feb", "Apr", "Jun", "Jun", "Jul"] and peak[8] == "Jun"
two = TOT[0] + TOT[1]; assert two == 1681565
ALL_PEOPLE, ALL_VIEWS = 1255, 7805425
june_foot = [r[0] for r, p in zip(R, peak) if p == "Jun" and r[1] == "football"]; assert len(june_foot) == 3
assert abs(TOT[2] - TOT[3]) < 5000

fig = new_poster()
header(fig, "Uzbekistan's most-read sports names\non Wikipedia in 2026",
       "English Wikipedia, page views from January to November 2026: sportspeople who are citizens of\n"
       "Uzbekistan and compete or competed for it. The small bars show the eleven months, one by one.",
       kicker="WIKIPEDIA  ·  PAGE VIEWS  ·  JANUARY–NOVEMBER 2026", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XR, XN, XS0, XS1, XP, XV = 0.075, 0.088, 0.420, 0.600, 0.625, 0.940
yh = 0.778
for x, t, ha in ((XN, "NAME AND SPORT", "left"), (XS0, "JAN TO NOV", "left"), (XP, "PEAK MONTH", "left"), (XV, "PAGE VIEWS", "right")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0327; ytop = 0.750
bw = (XS1 - XS0)/11
for i, ((name, sport, m, why), tot, pk) in enumerate(zip(R, TOT, peak)):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.002), 0.910, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
    ax.text(XR, y, f"{i+1}", fontsize=8.4, color=YELLOW if i < 4 else MUTED, fontweight="bold", ha="right", va="center")
    ax.text(XN, y + 0.0058, name, fontsize=9.0, color=CREAM, fontweight="bold", va="center")
    ax.text(XN, y - 0.0082, sport, fontsize=6.4, color=MUTED, va="center")
    mx = max(m); h0 = 0.0215
    for k, v in enumerate(m):
        h = max(0.0012, h0*v/mx)
        ax.add_patch(plt.Rectangle((XS0 + k*bw + bw*0.14, y - h0/2), bw*0.72, h, fc=YELLOW if v == mx else BLUE, ec="none", zorder=3))
    ax.text(XP, y, pk + (f"  ·  {why}" if why else ""), fontsize=7.8, color=TEXT if why else MUTED, va="center")
    ax.text(XV, y, f"{tot:,}", fontsize=10, color=CREAM, fontweight="bold", ha="right", va="center")
yend = ytop - 14*rh - rh/2
facts_row(ax, yend - 0.022, [("1.68 million", "views for two figure skaters of the 1998\nOlympic team: the parents of Ilia Malinin"),
                             ("540,000 each", "for Sindarov and Khusanov: a chess player\nand a footballer, almost level"),
                             ("June", "the month of Uzbekistan's first World Cup:\nthe peak for three footballers on the list")])
idea_strip(fig, "The two most-read names skated for Uzbekistan a quarter of a century ago. In February their son competed for\nthe USA at the Winter Olympics, and the world looked up his parents.", y=0.094, h=0.050)
footer(fig, "Source: Wikimedia pageviews API, English Wikipedia, views by people (not bots), 1 Jan to 30 Nov 2026, read 6 Dec 2026. The list: people whom Wikidata names as citizens\n"
            "of Uzbekistan, with a sport as occupation; athletes whose sporting country is only another country are left out. Each row's bars have their own scale; yellow is the peak month.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yend)
