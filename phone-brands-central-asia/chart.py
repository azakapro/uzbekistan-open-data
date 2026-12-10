import sys; sys.path.insert(0, ".")
from poster import *
# StatCounter Global Stats, mobile vendor market share, November 2026 (five country pages read 6 Dec 2026)
D = [("Uzbekistan", 30.43, 27.82, 16.47, "Honor 7.1%"), ("Kazakhstan", 24.29, 18.2, 34.24, "Vivo 5.5%"), ("Kyrgyzstan", 18.72, 38.58, 24.85, "Honor 2.6%"),
     ("Tajikistan", 37.22, 25.71, 11.3, "Tecno 4.9%"), ("Turkmenistan", 41.12, 22.62, 11.66, "Vivo 5.6%")]
for n, s_, x, a, f in D: assert 74 < s_ + x + a < 83
uz = D[0]; assert round(uz[1] + uz[2], 2) == 58.25 and max(uz[1:4]) == uz[1] and max(D[1][1:4]) == D[1][3] and max(D[2][1:4]) == D[2][2]
SAM, XIA, APP = BLUE, ORANGE, CREAM
fig = new_poster()
header(fig, "Samsung leads in Uzbekistan, Apple\nin Kazakhstan, Xiaomi in Kyrgyzstan",
       "Which phone brands people in Central Asia go online with: share of mobile web use by brand,\nNovember 2026.", kicker="STATCOUNTER  ·  5 COUNTRIES  ·  NOVEMBER 2026", title_size=26)
ax = full_ax(fig); X0, W = 0.300, 0.640; rows = []
for n, s_, x, a, f in D:
    lead = max((s_, "Samsung"), (x, "Xiaomi"), (a, "Apple"))[1]; o = 100 - s_ - x - a
    rows.append([("name", 0.062, n, YELLOW if n == "Uzbekistan" else CREAM, "left", 0.012, 11.5), ("dim", 0.062, f"{lead} leads  ·  4th: {f}", None, "left", -0.012),
                 ("seg", X0, W * s_ / 100, SAM, f"{s_:.1f}", "#0D1420"), ("seg", X0 + W * s_ / 100, W * x / 100, XIA, f"{x:.1f}", "#0D1420"),
                 ("seg", X0 + W * (s_ + x) / 100, W * a / 100, APP, f"{a:.1f}", "#0D1420"), ("seg", X0 + W * (s_ + x + a) / 100, W * o / 100, LINE, f"{o:.0f}", MUTED)])
yend, rh = table_block(ax, [(0.062, "COUNTRY", "left"), (X0, "SHARE OF MOBILE WEB USE, %", "left")], rows)
legend_line(ax, yend - 0.012, [(SAM, "Samsung"), (XIA, "Xiaomi"), (APP, "Apple"), (LINE, "all other brands")])
finish(fig, ax, yend - 0.040, [("16.5%", "of mobile web use in Uzbekistan is on\niPhones. In Kazakhstan: 34.2%"), ("58%", "Samsung and Xiaomi together\nin Uzbekistan"),
                               ("3 brands", "hold 74% to 82% of web use\nin each of the five countries")],
       "Three brands hold about three quarters of every market in the region. Which of them leads\nchanges at each border.",
       "Source: StatCounter Global Stats, mobile vendor market share, November 2026, country pages read 6 Dec 2026. StatCounter counts page views on websites\n"
       "that carry its tracker, by the brand of the phone: a share of web use, not of phones sold or owned.",
       "image.png")
