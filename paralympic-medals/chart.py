import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# IPC Historical Results Archive (db.ipc-services.org/hira, country profile UZB), read 6 Dec 2026. Summer Games only.
GAMES = [("London 2012", 0, 1, 0), ("Rio 2016", 8, 6, 17), ("Tokyo 2020", 8, 5, 6), ("Paris 2024", 10, 9, 7)]
SPORT = [("Athletics", 16, 7, 9), ("Judo", 6, 5, 10), ("Swimming", 2, 4, 9), ("Taekwondo", 2, 2, 0), ("Powerlifting", 0, 2, 1), ("Shooting", 0, 1, 1)]
TEAM = {"Athens 2004": (1, 0), "Beijing 2008": (2, 0), "London 2012": (8, 2), "Rio 2016": (22, 10), "Tokyo 2020": (25, 19), "Paris 2024": (35, 29)}
tot = lambda rows: tuple(sum(r[i] for r in rows) for i in (1, 2, 3))
assert tot(GAMES) == tot(SPORT) == (26, 21, 30) and sum(tot(GAMES)) == 77
assert [sum(g[1:]) for g in GAMES] == [1, 31, 19, 26] and [sum(s[1:]) for s in SPORT] == [32, 21, 15, 4, 3, 2]
OLY_G, OLY_ALL, OLY_PARIS_G = 19, 50, 8          # Olympic team 1994-2024 (Olympedia, post #151)
assert sum(TEAM["Paris 2024"]) == 64 and sum(TEAM["Beijing 2008"]) == 2
GOLD, SILVER, BRONZE = "#FACC15", "#D3DAE6", "#C8763A"

fig = new_poster()
header(fig, "77 Paralympic medals in four Games.\nThe Olympic team has 50 in thirty years",
       "Every medal of Uzbekistan's team at the Summer Paralympic Games. The first came in London in 2012.\n"
       "One dot is one medal.",
       kicker="PARALYMPIC GAMES 2012–2024  ·  EVERY MEDAL", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XN, XD, XS, XT = 0.060, 0.262, 0.862, 0.940
rh = 0.0408
def section(ytitle, title, rows, legend=False):
    ax.text(0.045, ytitle, title, fontsize=6.8, color=MUTED, fontweight="bold", va="center")
    ax.text(XS, ytitle, "GOLD · SILVER · BRONZE", fontsize=6.2, color=MUTED, fontweight="bold", va="center", ha="right")
    ax.text(XT, ytitle, "ALL", fontsize=6.8, color=MUTED, fontweight="bold", va="center", ha="right")
    if legend:
        for k, (lab, c) in enumerate((("gold", GOLD), ("silver", SILVER), ("bronze", BRONZE))):
            ax.scatter([XD + 0.004 + k*0.080], [ytitle], s=40, color=c, zorder=4); ax.text(XD + 0.016 + k*0.080, ytitle, lab, fontsize=7.2, color=TEXT, va="center")
    for i, (name, g, s, b) in enumerate(rows):
        y = ytitle - 0.032 - i*rh
        ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.0025), 0.910, rh - 0.005, boxstyle="round,pad=0,rounding_size=0.005", fc=PANEL, ec="none", zorder=0))
        ax.text(XN, y, name, fontsize=10, color=CREAM, fontweight="bold", va="center")
        for k, c in enumerate([GOLD]*g + [SILVER]*s + [BRONZE]*b):
            ax.scatter([XD + 0.006 + k*0.0152], [y], s=50, color=c, edgecolors="none", zorder=4)
        ax.text(XS, y, f"{g} · {s} · {b}", fontsize=8.6, color=TEXT, va="center", ha="right")
        n = g + s + b
        ax.text(XT, y, f"{n}", fontsize=13, color=YELLOW if n >= 26 else CREAM, fontweight="bold", va="center", ha="right")
    return ytitle - 0.032 - (len(rows) - 1)*rh - rh/2
y = section(0.772, "BY GAMES", GAMES, legend=True)
y = section(y - 0.030, "BY SPORT", SPORT)
ax.plot([0.045, 0.955], [y - 0.010, y - 0.010], color=LINE, lw=0.8)
yt = y - 0.030
ax.text(XN, yt, "All four Games", fontsize=10, color=CREAM, fontweight="bold", va="center")
ax.text(XS, yt, "26 · 21 · 30", fontsize=8.6, color=YELLOW, fontweight="bold", va="center", ha="right")
ax.text(XT, yt, "77", fontsize=14, color=YELLOW, fontweight="bold", va="center", ha="right")
facts_row(ax, yt - 0.040, [("26 golds", f"in three Games, 2016 to 2024. The Olympic\nteam has {OLY_G} since 1994"),
                           ("13th in Paris", f"with 10 golds. The Olympic team was also\n13th there, with {OLY_PARIS_G}"),
                           ("64 athletes", "in Paris: 35 men and 29 women.\nIn Beijing in 2008 the team was two people")])
idea_strip(fig, "Athletics gave the Paralympic team 32 of its 77 medals. The Olympic team has not yet won one in athletics.", y=0.094, h=0.046)
footer(fig, "Source: International Paralympic Committee, Historical Results Archive (db.ipc-services.org/hira), country profile of Uzbekistan, read 6 Dec 2026. Summer Games only;\n"
            "the team took part from 2004 and won its first medal in 2012. Olympic figures for comparison: Olympedia (19 gold and 50 medals in all, 1994–2024).")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, y, yt)
