import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
assert EF_CITIES[0] == ("Tashkent", 463) and EF_CITIES[-1] == ("Navoiy", 399) and EF["writing"] - EF["listening"] == 139
assert [c[1] for c in EF_CITIES] == sorted((c[1] for c in EF_CITIES), reverse=True)
fig = new_poster()
header(fig, "English in Uzbekistan, city by city:\nTashkent first, Navoiy last",
       "Average score of adults from each city who took EF's online English test, in the EF English\nProficiency Index 2026. Uzbekistan as a whole: 421, 101st of 117 countries.",
       kicker="EF ENGLISH PROFICIENCY INDEX 2026  ·  13 CITIES", title_size=26)
ax = full_ax(fig); X0, W, LO, HI = 0.300, 0.520, 350, 480; rows = []
for i, (c, s) in enumerate(EF_CITIES):
    col = YELLOW if c == "Tashkent" else (GREEN if s >= EF["score"] else ORANGE)
    rows.append([("rank", 0.080, f"{i+1}"), ("name", 0.095, c, YELLOW if c == "Tashkent" else None), ("bar", X0, W * (s - LO) / (HI - LO), col), ("val", X0 + W * (s - LO) / (HI - LO) + 0.012, f"{s}")])
yend, rh = table_block(ax, [(0.095, "CITY", "left"), (X0, "EF EPI SCORE (AXIS FROM 350)", "left")], rows)
legend_line(ax, yend - 0.012, [(GREEN, "above the national score of 421"), (ORANGE, "below it"), (YELLOW, "Tashkent")])
finish(fig, ax, yend - 0.040, [("514 vs 375", "writing against listening: the widest\ngap of the four skills"), ("480", "teachers score highest by job;\nadmin and clerical staff lowest, 366"),
                               ("−8", "points since 2025. Kazakhstan 424,\nKyrgyzstan 445, Turkmenistan 476")],
       "Uzbek test-takers write English much better than they understand it by ear. Listening is the\nskill to work on.",
       "Source: EF Education First, EF English Proficiency Index 2026, fact sheets for Uzbekistan and its neighbours (ef.com/epi), read 6 Dec 2026. The index is based on adults who took the\nEF SET test online in 2025; they chose to take it, so they are not a random sample of the population. Global average: 485.",
       "image.png")
