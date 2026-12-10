import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# GitHub user search API, read 6 Dec 2026. Accounts whose profile location names Uzbekistan or one of its big cities
# (Uzbekistan, Tashkent, Toshkent, Uzbekiston, Ozbekiston, Узбекистан, Ташкент, Samarkand, Samarqand, Bukhara, Fergana, Andijan, Namangan, Nukus).
TOTAL = 24273; ORGS = 1713
YEAR = {2010: 13, 2011: 29, 2012: 65, 2013: 143, 2014: 146, 2015: 195, 2016: 303, 2017: 407, 2018: 509, 2019: 771, 2020: 1850,
        2021: 3324, 2022: 3986, 2023: 3543, 2024: 2907, 2025: 3268, 2026: 2807}
LANG = [("Python", 3668), ("JavaScript", 2552), ("Java", 1117), ("TypeScript", 697), ("PHP", 562), ("C#", 505), ("C++", 369), ("Dart", 352),
        ("Kotlin", 324), ("Go", 146), ("Swift", 128), ("Rust", 27)]
HTML, CSS = 5393, 1582
CITY = [("Tashkent", 12116), ("Samarkand", 957), ("Fergana", 947), ("Andijan", 749), ("Khorezm", 684), ("Namangan", 589), ("Bukhara", 399)]
R10, R0, F100 = 9302, 3987, 146
assert TOTAL - sum(YEAR.values()) == 7
since23 = sum(YEAR[y] for y in (2023, 2024, 2025, 2026)); assert since23 == 12525 and round(since23/TOTAL*100) == 52
assert max(YEAR, key=YEAR.get) == 2022 and round(CITY[0][1]/TOTAL*100) == 50
assert f"{LANG[0][1]/LANG[1][1]:.1f}" == "1.4" and round(R10/TOTAL*100) == 38 and round(R0/TOTAL*100) == 16
assert sum(YEAR[y] for y in range(2010, 2020)) == 2581 and round(YEAR[2022]/YEAR[2019]) == 5

CITY8 = CITY + [("Kashkadarya", 347)]
LANG8 = LANG[:8]
fig = new_poster()
header(fig, "24,273 GitHub accounts say they are\nfrom Uzbekistan. Half joined since 2023",
       "Every GitHub account whose profile location names Uzbekistan or one of its big cities, counted on\n"
       "6 December 2026. The bars show how many of them were created in each year.",
       kicker="GITHUB  ·  24,273 ACCOUNTS  ·  12,116 IN TASHKENT", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
# legend
yl = 0.770
for x, c, lab in ((0.045, GREEN, "created since 2023: 12,525 accounts, 52%"), (0.375, BLUE, "created earlier")):
    ax.add_patch(FancyBboxPatch((x, yl - 0.005), 0.016, 0.010, boxstyle="round,pad=0,rounding_size=0.002", fc=c, ec="none"))
    ax.text(x + 0.023, yl, lab, fontsize=7.4, color=TEXT, va="center")
# bars by year
ys = list(range(2015, 2027)); YB, HM = 0.500, 0.215; W = 0.910/len(ys)
ax.plot([0.045, 0.955], [YB, YB], color=LINE, lw=0.8)
for i, y in enumerate(ys):
    v = YEAR[y]; xc = 0.045 + (i + 0.5)*W; h = HM*v/3986
    ax.add_patch(FancyBboxPatch((xc - W*0.36, YB), W*0.72, h, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN if y >= 2023 else BLUE, ec="none", zorder=3))
    ax.text(xc, YB + h + 0.010, f"{v:,}", fontsize=8.2, color=CREAM, fontweight="bold", ha="center", va="center")
    ax.text(xc, YB - 0.014, str(y) if y < 2026 else "2026*", fontsize=7.6, color=MUTED, ha="center", va="center")
# two aligned lists
def table(x0, x1, title, rows, vmax, c):
    yt = 0.452
    ax.text(x0, yt, title, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
    rh = 0.0335
    for i, (n, v) in enumerate(rows):
        y = yt - 0.030 - i*rh
        ax.add_patch(FancyBboxPatch((x0, y - rh/2 + 0.002), x1 - x0, rh - 0.004, boxstyle="round,pad=0,rounding_size=0.004", fc=PANEL, ec="none", zorder=0))
        ax.text(x0 + 0.013, y, n, fontsize=9.0, color=CREAM, fontweight="bold", va="center")
        b0 = x0 + 0.135; bmax = x1 - x0 - 0.135 - 0.085
        ax.add_patch(FancyBboxPatch((b0, y - 0.006), max(0.004, bmax*v/vmax), 0.012, boxstyle="round,pad=0,rounding_size=0.003", fc=c, ec="none", zorder=3))
        ax.text(x1 - 0.013, y, f"{v:,}", fontsize=9.4, color=CREAM, fontweight="bold", ha="right", va="center")
table(0.045, 0.485, "MAIN PROGRAMMING LANGUAGE OF THE ACCOUNT", LANG8, LANG8[0][1], BLUE)
table(0.515, 0.955, "CITY OR REGION NAMED IN THE PROFILE", CITY8, CITY8[0][1], GREEN)
idea_strip(fig, "Five times more accounts were created in 2022 than in 2019. Python leads JavaScript 1.4 to 1,\nand half of all the accounts are in Tashkent.", y=0.094, h=0.050)
footer(fig, "Source: GitHub user search (api.github.com), read 6 Dec 2026. Counted: accounts whose location field names Uzbekistan, Tashkent, Samarkand, Bukhara, Fergana, Andijan,\n"
            "Namangan or Nukus in Latin or Cyrillic spelling; 1,713 are organisations. Accounts with an empty location are not counted. *2026: to 6 December. Language = the language\n"
            "of most of an account's repositories, as GitHub defines it; HTML (5,393 accounts) and CSS (1,582) are left out of the list.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
