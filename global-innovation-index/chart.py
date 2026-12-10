import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
assert GII_STRONG[0][0] == 2 and GII_WEAK[6][0] == 99 and len(GII_STRONG) == 10 and len(GII_WEAK) == 11
fig = new_poster()
header(fig, "2nd in the world for science graduates,\n99th for research spending",
       "Uzbekistan's best and worst indicators in the Global Innovation Index 2026, by world rank among\n139 economies. Overall: 77th, up from 93rd in 2020.",
       kicker="WIPO  ·  GLOBAL INNOVATION INDEX 2026  ·  RANK 77", title_size=26)
ax = full_ax(fig)
L, R = GII_STRONG, GII_WEAK
rowsL = [[("val", 0.095, f"{r}", GREEN, "right", 0, 11), ("txt", 0.108, n, TEXT, "left", 0, 7.5)] for r, n in L]
rowsR = [[("val", 0.553, f"{r}", ORANGE, "right", 0, 11), ("txt", 0.566, n, TEXT, "left", 0, 7.5)] for r, n in R]
y1, rh = table_block(ax, [(0.062, "STRENGTHS: WORLD RANK", "left")], rowsL, top=0.766, bot=0.272, x0=0.045, w=0.448)
y2, rh2 = table_block(ax, [(0.520, "WEAKNESSES: WORLD RANK", "left")], rowsR, top=0.766, bot=0.272, x0=0.507, w=0.448)
yend = min(y1, y2)
ax.text(0.062, yend - 0.022, "GII RANK:", fontsize=6.8, color=MUTED, fontweight="bold", va="center")
x = 0.140
for yy, r in GII_HIST:
    ax.text(x, yend - 0.022, f"{yy}  {r}", fontsize=8.4, color=YELLOW if yy == 2026 else CREAM, fontweight="bold", va="center"); x += 0.115
finish(fig, ax, yend - 0.052, [("36.8%", "of graduates are in science and\nengineering: 2nd in the world"), ("0.1%", "of GDP goes to research and\ndevelopment: 99th"),
                               ("68 / 78", "rank for innovation inputs and for\noutputs: more goes in than comes out")],
       "Uzbekistan produces engineers and backs startups, but spends 0.1% of GDP on research. The gap\nbetween inputs and outputs is where the next places in the ranking are.",
       "Source: WIPO, Global Innovation Index 2026, economy profile of Uzbekistan (wipo.int/edocs/gii-ranking/2026/uz.pdf), published 29 Sep 2026.\nThe strengths and weaknesses are WIPO's own selection of indicators; some names are shortened. Kazakhstan was 73rd, Kyrgyzstan 92nd, Tajikistan 112th.",
       "image.png")
