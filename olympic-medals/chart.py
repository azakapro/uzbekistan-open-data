import sys; sys.path.insert(0, ".")
from poster import *
from collections import Counter, defaultdict
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

M = [l.strip().split("|") for l in open("local_file") if l.strip()]
assert len(M) == 50
tot = Counter(m[4] for m in M)
assert (tot["Gold"], tot["Silver"], tot["Bronze"]) == (19, 8, 23)
by_sport = defaultdict(Counter); by_games = defaultdict(Counter); cell = defaultdict(list)
for g, s, ev, who, md in M:
    by_sport[s][md] += 1; by_games[g][md] += 1; cell[(s, g)].append(md)
# cross-check against Olympedia's own summary tables (read 6 Dec 2026)
OLY_SPORT = {"Boxing": (10, 2, 8), "Wrestling": (3, 2, 5), "Weightlifting": (2, 1, 1), "Taekwondo": (2, 1, 0), "Judo": (1, 2, 7),
             "Freestyle Skiing": (1, 0, 0), "Artistic Gymnastics": (0, 0, 1), "Trampolining": (0, 0, 1)}
OLY_GAMES = {"2024 S": (8, 2, 3), "2016 S": (4, 2, 7), "2020 S": (3, 0, 2), "2004 S": (2, 1, 2), "2000 S": (1, 1, 2), "1994 W": (1, 0, 0),
             "2008 S": (0, 1, 3), "1996 S": (0, 1, 1), "2012 S": (0, 0, 3)}
for s, v in OLY_SPORT.items(): assert (by_sport[s]["Gold"], by_sport[s]["Silver"], by_sport[s]["Bronze"]) == v, s
for g, v in OLY_GAMES.items(): assert (by_games[g]["Gold"], by_games[g]["Silver"], by_games[g]["Bronze"]) == v, g
assert set(by_sport) == set(OLY_SPORT) and set(by_games) == set(OLY_GAMES)
FIGHT = ["Boxing", "Wrestling", "Judo", "Taekwondo"]; OTHER = ["Weightlifting", "Artistic Gymnastics", "Trampolining", "Freestyle Skiing"]
nf = sum(sum(by_sport[s].values()) for s in FIGHT); gf = sum(by_sport[s]["Gold"] for s in FIGHT)
no = sum(sum(by_sport[s].values()) for s in OTHER); go = sum(by_sport[s]["Gold"] for s in OTHER)
assert (nf, gf, no, go) == (43, 16, 7, 3)
assert sum(by_sport["Boxing"].values()) == 20 and by_sport["Boxing"]["Gold"] == 10
g9616 = sum(by_games[g]["Gold"] for g in ("1996 S", "2000 S", "2004 S", "2008 S", "2012 S", "2016 S")); assert g9616 == 7 and by_games["2024 S"]["Gold"] == 8
women = [m for m in M if "Women" in m[2]]; assert len(women) == 4
assert [m[3] for m in women if m[4] == "Gold" and m[0].endswith("S")] == ["Diyora Keldiyorova"]
per = Counter(m[3] for m in M); assert len(per) == 42
twice = sorted(a for a in per if sum(1 for m in M if m[3] == a and m[4] == "Gold") == 2); assert twice == ["Bakhodir Jalolov", "Hasanboy Dusmatov", "Ulugbek Rashitov"]
assert per["Rishod Sobirov"] == 3 and max(per.values()) == 3

GAMES = [("1994 W", "1994", "winter"), ("1996 S", "1996", "Atlanta"), ("2000 S", "2000", "Sydney"), ("2004 S", "2004", "Athens"), ("2008 S", "2008", "Beijing"),
         ("2012 S", "2012", "London"), ("2016 S", "2016", "Rio"), ("2020 S", "2020", "Tokyo"), ("2024 S", "2024", "Paris")]
GOLD, SILVER, BRONZE = "#FACC15", "#D3DAE6", "#C8763A"
COL = {"Gold": GOLD, "Silver": SILVER, "Bronze": BRONZE}; ORDER = {"Gold": 0, "Silver": 1, "Bronze": 2}

fig = new_poster()
header(fig, "All 50 Olympic medals of Uzbekistan:\n43 came from four fighting sports",
       "Every medal Uzbekistan has won at the Olympic Games since its first own team in 1994,\n"
       "placed by sport and by Games. One dot is one medal.",
       kicker="OLYMPIC GAMES 1994–2024  ·  EVERY MEDAL", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
CX0, CW = 0.262, 0.0672
cx = lambda j: CX0 + CW*(j + 0.5)
XT = 0.918
# column headers
yh = 0.772
for j, (g, yr, city) in enumerate(GAMES):
    ax.text(cx(j), yh, yr, fontsize=9.2, color=CREAM, fontweight="bold", ha="center", va="center")
    ax.text(cx(j), yh - 0.0135, city, fontsize=6.4, color=MUTED, ha="center", va="center")
ax.text(XT, yh, "All", fontsize=9.2, color=CREAM, fontweight="bold", ha="center", va="center")
ax.text(XT, yh - 0.0135, "Games", fontsize=6.4, color=MUTED, ha="center", va="center")

def dots(xc, yc, meds):
    meds = sorted(meds, key=lambda m: ORDER[m]); n = len(meds)
    rows = [meds] if n <= 4 else [meds[:(n + 1)//2], meds[(n + 1)//2:]]
    dx, dy = 0.0148, 0.0122
    for r, row in enumerate(rows):
        y = yc + (len(rows) - 1)*dy/2 - r*dy
        for k, m in enumerate(row):
            x = xc + (k - (len(row) - 1)/2)*dx
            ax.scatter([x], [y], s=52, color=COL[m], edgecolors="none", zorder=4)

def group_label(y, text, c):
    ax.text(0.045, y, text, fontsize=7.4, color=c, fontweight="bold", va="center")

rh = 0.0495
def draw_rows(sports, ytop, band):
    for i, s in enumerate(sports):
        y = ytop - i*rh
        ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.003), 0.910, rh - 0.006, boxstyle="round,pad=0,rounding_size=0.006", fc=PANEL, ec="none", zorder=0))
        c = by_sport[s]; n = sum(c.values())
        ax.text(0.060, y + 0.0075, s.replace("Artistic Gymnastics", "Artistic gymnastics").replace("Freestyle Skiing", "Freestyle skiing"), fontsize=9.6, color=CREAM, fontweight="bold", va="center")
        parts = [f"{c[k]} {k.lower()}" for k in ("Gold", "Silver", "Bronze") if c[k]]
        ax.text(0.060, y - 0.0105, "  ·  ".join(parts), fontsize=6.6, color=MUTED, va="center")
        for j, (g, _, _) in enumerate(GAMES):
            if cell[(s, g)]: dots(cx(j), y, cell[(s, g)])
            else: ax.scatter([cx(j)], [y], s=3, color="#2A3853", zorder=2)
        ax.text(XT, y, f"{n}", fontsize=15 if n >= 10 else 12.5, color=band if n >= 10 else CREAM, fontweight="bold", ha="center", va="center")
    return ytop - len(sports)*rh

group_label(0.740, f"FIGHTING SPORTS  ·  {nf} MEDALS, {gf} GOLD", GREEN)
# legend, right side of the same line
lx = 0.700
for k, (lab, c) in enumerate((("gold", GOLD), ("silver", SILVER), ("bronze", BRONZE))):
    ax.scatter([lx + k*0.088], [0.740], s=44, color=c, zorder=4)
    ax.text(lx + k*0.088 + 0.012, 0.740, lab, fontsize=7.2, color=TEXT, va="center")
yend = draw_rows(FIGHT, 0.740 - 0.016 - rh/2, GREEN)
yg2 = yend + rh/2 - 0.014
group_label(yg2, f"OTHER SPORTS  ·  {no} MEDALS, {go} GOLD", BLUE)
yend = draw_rows(OTHER, yg2 - 0.016 - rh/2, BLUE)
# totals row
yt = yend + rh/2 - 0.030
ax.plot([0.045, 0.955], [yt + 0.026, yt + 0.026], color=LINE, lw=0.8)
ax.text(0.060, yt + 0.004, "Medals at each Games", fontsize=9.0, color=CREAM, fontweight="bold", va="center")
ax.text(0.060, yt - 0.013, "of them gold", fontsize=6.6, color=MUTED, va="center")
for j, (g, _, _) in enumerate(GAMES):
    n = sum(by_games[g].values()); hi = g in ("2016 S", "2024 S")
    ax.text(cx(j), yt + 0.004, f"{n}", fontsize=13, color=YELLOW if hi else CREAM, fontweight="bold", ha="center", va="center")
    ax.text(cx(j), yt - 0.013, f"{by_games[g]['Gold']} gold" if by_games[g]["Gold"] else "no gold", fontsize=6.4, color=MUTED, ha="center", va="center")
ax.text(XT, yt + 0.004, "50", fontsize=15, color=YELLOW, fontweight="bold", ha="center", va="center")
ax.text(XT, yt - 0.013, "19 gold", fontsize=6.4, color=MUTED, ha="center", va="center")
# three facts
yf = yt - 0.050
F = [("20 of 50", "medals are from boxing,\nand 10 of the 19 golds"),
     ("8 golds in Paris", f"more than in the six Summer Games\nfrom 1996 to 2016 together ({g9616})"),
     ("42 athletes", "won the 50 medals. Three won gold twice:\nJalolov, Dusmatov and Rashitov")]
for k, (big, small) in enumerate(F):
    x = 0.045 + k*0.310
    ax.text(x, yf, big, fontsize=14.5, color=YELLOW, fontweight="bold", va="top")
    ax.text(x, yf - 0.026, small, fontsize=7.5, color=TEXT, va="top", linespacing=1.35)
idea_strip(fig, "Uzbekistan's Olympic record is a record of fighters. No medal yet in athletics, swimming or any team sport.", y=0.094, h=0.046)
footer(fig, "Source: Olympedia (olympedia.org), Uzbekistan's results at every Games, read 6 Dec 2026. Medals as they stand today: results annulled later are not counted.\n"
            "2020 = the Tokyo Games, held in 2021. Winter Games after 1994: no medals. Left out: the Youth Olympic Games, and medals won in the Soviet and Unified teams before 1994.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yt, yf)
