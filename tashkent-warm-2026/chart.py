import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
D = [(m, a, n, round(a - n, 1)) for m, a, n in T2026]; MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct"]
assert all(d > 0 for *_, d in D) and max(D, key=lambda x: x[3])[0] == 2 and D[1][3] == 6.0 and round(sum(d for *_, d in D) / 10, 1) == 2.3
assert T_JANOCT_RANK[0] == (2026, 19.57) and T_JANOCT_RANK[1][0] == 2025
fig = new_poster()
header(fig, "January to October 2026: every month\nwas warmer than normal in Tashkent",
       "Average temperature of each month of 2026 at the Tashkent weather station, against the normal\nfor that month (average of 1991-2020). January to October.",
       kicker="TASHKENT WEATHER STATION 38457  ·  JAN-OCT 2026", title_size=26)
ax = full_ax(fig); X0, W, HI = 0.200, 0.560, 32.0; rows = []
for (m, a, n, d), lab in zip(D, MON):
    rows.append([("name", 0.062, lab, CREAM, "left", 0, 11), ("bar", X0, W * n / HI, "#3B4A66", 0.010), ("bar", X0, W * a / HI, ORANGE if d >= 2.5 else YELLOW, -0.010),
                 ("dim", X0 + W * n / HI + 0.008, f"{n:.1f}", MUTED, "left", 0.010, 7.6), ("val", X0 + W * a / HI + 0.008, f"{a:.1f}°", None, "left", -0.010, 9.4),
                 ("val", 0.940, f"+{d:.1f}°", ORANGE if d >= 2.5 else YELLOW, "right", 0, 12)])
yend, rh = table_block(ax, [(0.062, "MONTH", "left"), (X0, "MONTHLY MEAN, °C", "left"), (0.940, "ABOVE NORMAL", "right")], rows)
legend_line(ax, yend - 0.012, [("#3B4A66", "normal, 1991-2020"), (YELLOW, "2026"), (ORANGE, "2026, 2.5°C or more above normal")])
finish(fig, ax, yend - 0.040, [("10 of 10", "months above normal, by 2.3°C\non average"), ("19.6°C", "January-October mean: the warmest of\nthe 31 complete years since 1982"),
                               ("10.5°C", "in February, against a normal of 4.5.\nUzhydromet: the warmest on record")],
       "2025 was second: the two warmest of the 31 complete years are the last two. A warmer normal\nchanges what the city needs: shade, water, and cooling that does not overload the grid.",
       "Sources: Japan Meteorological Agency, ClimatView monthly data for Tashkent (WMO station 38457, from Uzhydromet's monthly CLIMAT reports), read 6 Dec 2026;\nUzhydromet on February 2026 (gov.uz/hydromet). November was not yet published. Years with a missing month (14 since 1982) are left out of the ranking.",
       "image.png")
