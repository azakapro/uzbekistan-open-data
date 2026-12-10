import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# Wikimedia siteinfo statistics of every open Wikipedia (348), read 6 Dec 2026: language, world rank by articles, articles, active editors (last 30 days)
CA = [("Uzbek", 39, 377358, 681), ("Kazakh", 50, 246620, 525), ("Tajik", 73, 119821, 153), ("Karakalpak", 80, 92150, 59), ("Kyrgyz", 89, 78026, 504), ("Turkmen", 200, 7364, 62)]
SAME = [("Hebrew", 37, 410317, 6505), ("Esperanto", 38, 391543, 410), ("Uzbek", 39, 377358, 681), ("Armenian", 40, 333773, 590), ("Danish", 41, 317077, 1509), ("Bulgarian", 42, 313480, 1653)]
BIG = [("English", 1, 7273986, 252465), ("Russian", 8, 2133243, 16655), ("Turkish", 25, 712428, 3951)]
NWIKI = 348
uz = CA[0]
assert uz[2] > sum(c[2] for c in CA[1:4]) - 100000 and uz[2] > CA[1][2] + CA[2][2]       # more than Kazakh and Tajik together
assert CA[1][2] + CA[2][2] == 366441
assert f"{SAME[0][3]/uz[3]:.1f}" == "9.6" and round(uz[2]/uz[3]) == 554 and round(BIG[0][2]/BIG[0][3]) == 29 and round(BIG[1][2]/BIG[1][3]) == 128

fig = new_poster()
header(fig, "The Uzbek Wikipedia: 377,358 articles,\nkept alive by 681 people",
       "Uzbek is the 39th biggest of the world's 348 Wikipedias and the biggest in Central Asia.\n"
       "Active editors are the people who made at least one edit in the last 30 days.",
       kicker="WIKIPEDIA  ·  348 LANGUAGES  ·  UZBEK IS No. 39", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
def block(title, rows, top, amax, emax):
    ax.text(0.045, top + 0.030, title, fontsize=7, color=DIM, fontweight="bold", va="center")
    ax.text(0.560, top + 0.030, "ARTICLES", fontsize=6.6, color=BLUE, fontweight="bold", va="center", ha="right")
    ax.text(0.942, top + 0.030, "ACTIVE EDITORS", fontsize=6.6, color=GREEN, fontweight="bold", va="center", ha="right")
    rh = 0.0365
    for i, (n, rk, a, e) in enumerate(rows):
        y = top - i*rh; me = n == "Uzbek"
        ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.003), 0.910, rh - 0.006, boxstyle="round,pad=0,rounding_size=0.005", fc="#12251F" if me else PANEL, ec=GREEN if me else "none", lw=1.1))
        ax.text(0.060, y, n, fontsize=10.6, color=CREAM if me else TEXT, fontweight="bold", va="center")
        ax.text(0.215, y, f"No. {rk}", fontsize=7.6, color=MUTED, va="center")
        ax.add_patch(FancyBboxPatch((0.285, y - 0.007), 0.180*a/amax, 0.014, boxstyle="round,pad=0,rounding_size=0.003", fc="#2F6FDB", ec="none"))
        ax.text(0.560, y, f"{a:,}", fontsize=10.2, color=CREAM, fontweight="bold", va="center", ha="right")
        ax.add_patch(FancyBboxPatch((0.610, y - 0.007), max(0.003, 0.230*e/emax), 0.014, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN, ec="none"))
        ax.text(0.942, y, f"{e:,}", fontsize=10.2, color=CREAM, fontweight="bold", va="center", ha="right")
    return top - len(rows)*rh
y = block("CENTRAL ASIA", CA, 0.742, 410317, 6505)
y = block("WIKIPEDIAS OF ABOUT THE SAME SIZE", SAME, y - 0.040, 410317, 6505)
ax.text(0.045, y - 0.004, "ARTICLES FOR ONE ACTIVE EDITOR", fontsize=7, color=DIM, fontweight="bold", va="center")
facts_row(ax, y - 0.022, [("554", "in the Uzbek Wikipedia: 377,358\narticles, 681 active editors"),
                          ("128", "in the Russian Wikipedia: 2.1 million\narticles, 16,655 active editors"),
                          ("29", "in the English Wikipedia: 7.3 million\narticles, 252,465 active editors")])
idea_strip(fig, "The Uzbek Wikipedia is bigger than the Kazakh and Tajik ones together. Hebrew has about as many articles\nand almost ten times more people editing them.", y=0.094, h=0.050)
footer(fig, "Source: Wikimedia site statistics for all 348 open Wikipedias (each wiki's own statistics page), read 6 Dec 2026. Articles = content pages; active editors = registered\n"
            "users with at least one action in the last 30 days. Many small wikis grew through automatically created articles, so size alone does not measure quality.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out)
