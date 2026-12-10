import sys; sys.path.insert(0, ".")
from poster import *
# StatCounter Global Stats, search engine market share, all platforms, November 2026 (five country pages read 6 Dec 2026)
D = [("Kazakhstan", 70.42, 27.7, 1.35), ("Uzbekistan", 80.73, 17.53, 1.32), ("Tajikistan", 84.86, 14.02, 0.75), ("Kyrgyzstan", 85.5, 12.85, 0.95), ("Turkmenistan", 92.38, 7.16, 0.31)]
assert [d[2] for d in D] == sorted((d[2] for d in D), reverse=True) and all(98 < d[1] + d[2] + d[3] <= 100 for d in D)
UZ_REST = {"DuckDuckGo": 0.24, "Yahoo!": 0.08, "Baidu": 0.06}; assert max(UZ_REST.values()) < 0.3
assert round(100 / 17.53, 1) == 5.7 and 80.73 > 80
G, Y = BLUE, YELLOW
fig = new_poster()
header(fig, "Four of five searches in Uzbekistan\ngo to Google. One in six to Yandex",
       "Which search engine people in Central Asia use: share of searches that led to a website,\nall devices, November 2026. Sorted by the share of Yandex.", kicker="STATCOUNTER  ·  5 COUNTRIES  ·  NOVEMBER 2026", title_size=26)
ax = full_ax(fig); X0, W = 0.300, 0.640; rows = []
for n, g, y, b in D:
    o = 100 - g - y
    rows.append([("name", 0.062, n, YELLOW if n == "Uzbekistan" else CREAM, "left", 0.012, 11.5), ("dim", 0.062, f"Bing {b}%  ·  all others {o - b:.1f}%", None, "left", -0.012),
                 ("seg", X0, W * g / 100, G, f"Google {g:.1f}", "#0D1420"), ("seg", X0 + W * g / 100, W * y / 100, Y, f"{y:.1f}", "#0D1420"), ("seg", X0 + W * (g + y) / 100, W * o / 100, LINE, "", MUTED)])
yend, rh = table_block(ax, [(0.062, "COUNTRY", "left"), (X0, "SHARE OF SEARCHES, %", "left")], rows)
legend_line(ax, yend - 0.012, [(G, "Google"), (Y, "Yandex"), (LINE, "Bing and all others")])
finish(fig, ax, yend - 0.040, [("80.7%", "Google's share in Uzbekistan.\nYandex: 17.5%"), ("27.7%", "Yandex in Kazakhstan: its highest\nshare in the region"),
                               ("1.3%", "Bing in Uzbekistan. Every other engine\nis below 0.3%")],
       "Two companies decide what Central Asia finds online. A website that wants readers in Uzbekistan\nhas to be visible in Google first and in Yandex second.",
       "Source: StatCounter Global Stats, search engine market share, all platforms, November 2026, country pages read 6 Dec 2026. StatCounter counts visits that\n"
       "search engines send to websites carrying its tracker. Questions put to AI assistants are not counted.",
       "image.png")
