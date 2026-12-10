import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
T = ABROAD_TOTAL; R = sorted(ABROAD, key=lambda r: -r[1])
assert round(T[7] / T[0] * 100, 1) == 50.5 and round(T[8] / T[0] * 100, 1) == 17.9 and round(T[4] / T[0] * 100) == 66 and round(T[2] / T[0] * 100) == 33
kk = dict((r[0], r) for r in ABROAD)
assert round(kk["Karakalpakstan"][9] / kk["Karakalpakstan"][1] * 100, 1) == 70.3 and round(kk["Kashkadarya"][8] / kk["Kashkadarya"][1] * 100, 1) == 73.2
fig = new_poster()
header(fig, "1.86 million people from Uzbekistan are\nabroad. Each region has its own route",
       "People who left Uzbekistan for a long period and were abroad on 1 May 2026, by home region and\nby country they went to.",
       kicker="MIGRATION AGENCY  ·  1 MAY 2026  ·  14 REGIONS", title_size=26)
ax = full_ax(fig); X0, W = 0.330, 0.610; C = [BLUE, YELLOW, ORANGE, GREEN, LINE]; rows = []
for r in R:
    tot = r[1]; parts = r[8:13]; row = [("name", 0.062, r[0], None, "left", 0.009, 9.6), ("dim", 0.062, f"{tot:,} abroad", None, "left", -0.010, 7.2)]
    x = X0
    for p, c in zip(parts, C):
        w = W * p / tot; sh = p / tot * 100
        row.append(("seg", x, w, c, f"{sh:.0f}" if sh >= 7 else "", "#0D1420" if c != LINE else MUTED)); x += w
    rows.append(row)
yend, rh = table_block(ax, [(0.062, "HOME REGION", "left"), (X0, "WHERE THEY ARE, % OF THE REGION'S PEOPLE ABROAD", "left")], rows)
legend_line(ax, yend - 0.012, [(BLUE, "Russia"), (YELLOW, "Kazakhstan"), (ORANGE, "Turkey"), (GREEN, "South Korea"), (LINE, "other countries")])
finish(fig, ax, yend - 0.040, [("50.5%", "are in Russia, 17.9% in Kazakhstan,\n8.1% in Turkey, 3.6% in South Korea"), ("70%", "of Karakalpakstan's people abroad\nare in Kazakhstan; Kashkadarya: 73% Russia"),
                               ("1 in 3", "is a woman. Two in three went\nto work, 44,060 to study")],
       "There is no single route. Karakalpakstan, Navoi and Tashkent region lean to Kazakhstan;\nBukhara and Kashkadarya to Russia. Job programmes abroad can follow these routes.",
       "Source: Migration Agency under the Cabinet of Ministers, “Information on persons who left for foreign countries for a long period”, as of 1 May 2026 (gov.uz/migration, statistics\nsection), read 6 Dec 2026. Regions sorted by the number of people abroad. Shares under 7% are not labelled. 354,898 people returned between 1 January and 1 May.",
       "image.png")
