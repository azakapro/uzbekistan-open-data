import sys; sys.path.insert(0, ".")
from poster import *
# cctld.uz/stat/ (registry of the .uz domain), read 6 Dec 2026, 20:01 Tashkent time; /stat/ns (30 busiest name servers, count and share of all NS records)
ACTIVE, START, NEW, REMOVED, GROWTH = 185854, 143785, 74395, 33764, 28.2
assert int((NEW - REMOVED) / START * 1000) / 10 == GROWTH
NS = {"ahost.uz, ahost.cloud": [5.65, 5.65, 4.80, 4.79, 3.58, 2.32, 2.32, 2.21, 2.21, 0.72, 0.72], "webspace.uz": [4.03, 4.03, 4.01, 3.83], "eskiz.uz": [2.66, 2.65, 2.17, 2.05],
      "billur.com": [1.54, 1.54, 0.96, 0.88], "zafar.uz": [1.04, 1.04], "airnet.uz": [0.58, 0.58], "tomas.uz": [0.64], "hostmaster.uz": [0.53], "pscloud.uz": [0.51]}
assert sum(len(v) for v in NS.values()) == 30
SH = sorted(((k, round(sum(v), 2), len(v)) for k, v in NS.items()), key=lambda t: -t[1])
top3 = sum(t[1] for t in SH[:3]); allsum = round(sum(t[1] for t in SH), 2); rest = round(100 - allsum, 2)
assert [t[1] for t in SH[:3]] == [34.97, 15.9, 9.53] and round(top3, 1) == 60.4 and rest == 29.76, (SH, top3, rest)
LEN = {2: 1295, 3: 19017, 4: 10187, 5: 14332, 8: 22197}; assert 36**2 == 1296 and LEN[3] > LEN[5] > LEN[4]
fig = new_poster()
header(fig, "The .uz zone has 185,854 domains.\nThree companies run 60% of it",
       "Every active .uz domain on 6 December 2026, by the company whose name servers answer for it:\nshare of all name-server records among the registry's 30 busiest servers.",
       kicker="CCTLD.UZ  ·  185,854 ACTIVE DOMAINS  ·  6 DEC 2026", title_size=26)
ax = full_ax(fig)
rows = []
for i, (k, sh, n) in enumerate(SH):
    rows.append([("rank", 0.075, f"{i+1}", YELLOW if i < 3 else MUTED), ("name", 0.088, k, None, "left", 0.008), ("dim", 0.088, f"{n} of the 30 busiest servers", None, "left", -0.011),
                 ("bar", 0.400, 0.40 * sh / SH[0][1], YELLOW if i < 3 else GREEN), ("val", 0.400 + 0.40 * sh / SH[0][1] + 0.012, f"{sh:.1f}%")])
rows.append([("name", 0.088, "all other servers", MUTED, "left", 0.008), ("dim", 0.088, "outside the 30 busiest", None, "left", -0.011), ("bar", 0.400, 0.40 * rest / SH[0][1], LINE), ("val", 0.400 + 0.40 * rest / SH[0][1] + 0.012, f"{rest:.1f}%", MUTED)])
yend, rh = table_block(ax, [(0.088, "NAME SERVERS OF", "left"), (0.400, "SHARE OF ALL NAME-SERVER RECORDS IN THE ZONE", "left")], rows)
legend_line(ax, yend - 0.012, [(YELLOW, f"the three largest: {top3:.1f}% together"), (GREEN, "other providers in the top 30")])
finish(fig, ax, yend - 0.040, [("+28%", "growth in 2026: 143,785 domains in January,\n74,395 new, 33,764 removed"),
                               ("1,295", "of the 1,296 possible two-character\nnames are taken"),
                               ("19,017", "names are three characters long: more\nthan four-character (10,187) or five (14,332)")],
       "When three providers answer for six in ten records of a national domain, their uptime is\nthe country's uptime online.",
       "Source: cctld.uz, the registry of the .uz domain (UZINFOCOM), statistics pages read 6 Dec 2026, 20:01 Tashkent time. A domain usually lists two to four\n"
       "name servers, so the shares are of server records, not of websites. Growth is the registry's own figure. 36 letters and digits give 36 x 36 = 1,296 names.",
       "image.png")
