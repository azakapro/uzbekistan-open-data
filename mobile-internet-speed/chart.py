import csv
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools', 'circle'))
from lib8 import *
R = list(csv.DictReader(open("mobile_internet_speed_uzbekistan.csv")))
v = [float(r["median_mobile_download_mbps"]) for r in R]
ratio = v[-1] / v[0]; assert 2.85 < ratio < 2.95
LBL = {"2023-09": "Sep 2023", "2025-01": "Jan 2025", "2025-06": "Jun 2025", "2025-12": "Dec 2025", "2026-08": "Aug 2026", "2026-11": "Nov 2026"}
fig, ytop = poster("Mobile internet is\nalmost 3 times faster", "Median mobile download speed in Uzbekistan, megabits per second,\nas measured by Speedtest",
                   "INTERNET   ·   SPEED")
ax = fig.add_axes([0.08, 0.20, 0.86, ytop - 0.06 - 0.20]); ax.set_facecolor(BG)
n = len(v)
for i, (r, x) in enumerate(zip(R, v)):
    last = i in (0, n - 1)
    ax.bar(i, x, width=0.62, color=BLUE if i == n - 1 else (GREY if i == 0 else LIGHTBLUE), zorder=2)
    ax.text(i, x + 1.2, f"{x:.1f}", ha="center", va="bottom", fontsize=17 if last else 13, fontweight="bold", color=BLUE if i == n - 1 else INK)
    ax.text(i, -2.5, LBL[r["month"]], ha="center", va="top", fontsize=11.5, color=TEXT)
ax.text(0, max(v) + 12, "×2.9", ha="left", va="bottom", fontsize=30, fontweight="bold", color=BLUE)
ax.text(0, max(v) + 8, "from September 2023 to November 2026", ha="left", va="top", fontsize=11.5, color=TEXT)
ax.set_xlim(-0.6, n - 0.4); ax.set_ylim(-9, max(v) + 26); ax.axis("off")
fig.text(0.06, 0.135, "Home internet: 94.5 Mbit/s in August 2026, the fastest among CIS countries.", fontsize=11.5, color=INK)
footer(fig, "Speedtest Global Index by Ookla, monthly median download speeds; months shown are those reported in the sources.\n"
       "Sources: Ministry of Digital Technologies (gov.uz); Kun.uz; Daryo; Anhor.uz; Inbusiness.kz.")
fig.savefig("image.png", facecolor=BG)
