import sys; sys.path.insert(0, ".")
from poster import *
# 1994-2022: Wikipedia "Uzbekistan at the Asian Games" (medal table by Games). 2026: The Times of Central Asia, 5 Oct 2026: 70 medals, 21 gold, 5th place.
G = [(1994, "Hiroshima", 11, 42, 5), (1998, "Bangkok", 6, 40, 10), (2002, "Busan", 15, 51, 5), (2006, "Doha", 11, 40, 7), (2010, "Guangzhou", 11, 56, 8),
     (2014, "Incheon", 9, 45, 11), (2018, "Jakarta–Palembang", 20, 69, 5), (2022, "Hangzhou", 22, 71, 5), (2026, "Aichi–Nagoya", 21, 70, 5)]
assert sum(g[2] for g in G[:8]) == 105 and sum(g[3] for g in G[:8]) == 414
GOLD, TOT = sum(g[2] for g in G), sum(g[3] for g in G); assert (GOLD, TOT) == (126, 484)
assert sum(g[2] for g in G[-3:]) == 63 == GOLD / 2 and sum(g[3] for g in G[-3:]) == 210
fifth = [g[0] for g in G if g[4] == 5]; assert fifth == [1994, 2002, 2018, 2022, 2026]
fig = new_poster()
header(fig, "Uzbekistan finished 5th in Asia\nfor the third Games in a row",
       "Every Summer Asian Games Uzbekistan has competed in, 1994 to 2026: gold medals, all medals\nand the place in the medal table.", kicker="ASIAN GAMES  ·  9 GAMES  ·  484 MEDALS", title_size=26)
ax = full_ax(fig); X0, W = 0.330, 0.430; rows = []
for y, host, g, t, r in G:
    hl = r == 5
    rows.append([("name", 0.062, f"{y}", YELLOW if y == 2026 else CREAM, "left", 0.009, 11), ("dim", 0.062, host, None, "left", -0.011),
                 ("seg", X0, W * g / 71, YELLOW, f"{g}", "#0D1420"), ("seg", X0 + W * g / 71, W * (t - g) / 71, "#3B4A66", f"{t - g}", TEXT),
                 ("val", X0 + W * t / 71 + 0.012, f"{t}"), ("val", 0.940, f"{r}th", GREEN if hl else MUTED, "right")])
yend, rh = table_block(ax, [(0.062, "GAMES", "left"), (X0, "MEDALS", "left"), (0.940, "PLACE", "right")], rows)
legend_line(ax, yend - 0.012, [(YELLOW, "gold"), ("#3B4A66", "silver and bronze"), (GREEN, "5th place: 1994, 2002, 2018, 2022, 2026")])
finish(fig, ax, yend - 0.040, [("63", "gold medals in the last three Games:\nexactly half of all 126 since 1994"), ("70", "medals in Aichi–Nagoya 2026,\n21 of them gold"),
                               ("484", "medals in nine Games")],
       "Until 2014 Uzbekistan moved between 5th and 11th place. Three Games in a row at 5th\nis a level, not a peak.",
       "Sources: 1994–2022: medal table in Wikipedia, 'Uzbekistan at the Asian Games'; 2026: The Times of Central Asia, 5 Oct 2026. Summer Games only.\n"
       "The place is by gold medals, as in the official table. Silver and bronze are shown together because the 2026 source gives gold and the total.",
       "image.png")
