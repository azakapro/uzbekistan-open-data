import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
H = EGDI_HIST; assert H[-1][1] == 32 and dict((y, r) for y, r, v in H)[2020] == 87 and 87 - 32 == 55 and 63 - 32 == 31
fig = new_poster()
header(fig, "UN e-government ranking: Uzbekistan\nrose from 87th to 32nd in six years",
       "Uzbekistan's place in the United Nations E-Government Development Index in every survey since\n2004 (lower is better), with the index score from 0 to 1. 2026 survey: 194 countries.",
       kicker="UN E-GOVERNMENT SURVEY 2026  ·  RANK 32", title_size=26)
ax = full_ax(fig); X0, W = 0.240, 0.420; rows = []
for y, r, v in H:
    hl = y == 2026
    rows.append([("name", 0.062, f"{y}", YELLOW if hl else CREAM, "left", 0, 10.5), ("bar", X0, W * v, YELLOW if hl else BLUE), ("val", X0 + W * v + 0.012, f"{v:.3f}", None),
                 ("val", 0.940, f"{r}", YELLOW if hl else (GREEN if r <= 69 else CREAM), "right", 0, 11.5)])
yend, rh = table_block(ax, [(0.062, "SURVEY", "left"), (X0, "INDEX SCORE, 0 TO 1", "left"), (0.940, "WORLD RANK", "right")], rows, top=0.766, bot=0.272)
ax.text(0.062, yend - 0.022, "CENTRAL ASIA IN 2026:", fontsize=6.8, color=MUTED, fontweight="bold", va="center")
x = 0.230
for c, r, v in EGDI_CA:
    t = ax.text(x, yend - 0.022, f"{c} {r}", fontsize=8.6, color=YELLOW if c == "Uzbekistan" else CREAM, fontweight="bold", va="center")
    x += 0.145
finish(fig, ax, yend - 0.052, [("32nd", "of 194 countries, between\nJapan (29th) and Canada (35th)"), ("0.89", "online services 0.89, telecoms 0.92,\nhuman capital 0.87"),
                               ("16th", "Kazakhstan, the best place in\nCentral Asia")],
       "After two decades between 63rd and 109th, the jump came in one survey: 31 places in two years.\nThe target in the Uzbekistan-2030 strategy is the top 30.",
       "Sources: UN DESA, E-Government Survey 2026, annex table (published 19 Nov 2026); earlier surveys: UN E-Government Knowledgebase, country page for Uzbekistan.\nThe 2026 survey changed parts of its method, so scores of different surveys are not compared point by point. The 2003 survey (rank 174, score 0) is left out.",
       "image.png")
