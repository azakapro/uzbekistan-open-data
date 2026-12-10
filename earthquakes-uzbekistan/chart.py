import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
from collections import Counter
DEC = Counter((int(d[:4]) // 10) * 10 for d, m in EQ_M5_1960); assert DEC == {1960: 5, 1970: 18, 1980: 21, 1990: 6, 2000: 7, 2010: 4, 2020: 1}, DEC
assert max(m for d, m in EQ_M5_1960 if d >= "1990") == 5.7 and max(d for d, m in EQ_M5_1960 if m >= 6) == "1984-03-19" and EQ_N == 205 and EQ_M5 == 18
assert sum(1 for d, m in EQ_M5_1960 if d >= "1990") == EQ_M5
fig = new_poster()
header(fig, "Uzbekistan's last earthquake of 6 or\nmore was in 1984. Since then: none",
       "Every earthquake of magnitude 5 or more recorded since 1960 with Uzbekistan as the nearest\nplace named, by year and magnitude.", kicker="USGS EARTHQUAKE CATALOGUE  ·  1960-2026", title_size=26)
ax = full_ax(fig)
cx = fig.add_axes([0.085, 0.300, 0.870, 0.455]); cx.set_facecolor(PANEL)
for s in cx.spines.values(): s.set_visible(False)
import datetime as dt
xs = [dt.date.fromisoformat(d).toordinal() / 365.25 + 1 for d, m in EQ_M5_1960]; ms = [m for d, m in EQ_M5_1960]
cols = [ORANGE if m >= 6 else (YELLOW if m >= 5.5 else BLUE) for m in ms]
cx.scatter(xs, ms, s=[(m - 4.4) ** 2.6 * 70 for m in ms], c=cols, alpha=0.85, edgecolors=BG, linewidths=0.8, zorder=3)
cx.set_xlim(1959, 2028); cx.set_ylim(4.85, 7.4); cx.tick_params(colors=MUTED, labelsize=7.5); cx.grid(color=LINE, lw=0.5); cx.set_axisbelow(True)
cx.set_xticks([1960, 1970, 1980, 1990, 2000, 2010, 2020]); cx.set_yticks([5, 5.5, 6, 6.5, 7]); cx.set_ylabel("magnitude", color=MUTED, fontsize=7.5)
cx.text(1973.8, 7.0, "Gazli 1976:\ntwo of 7.0", fontsize=7, color=CREAM, ha="right", va="center", fontweight="bold")
cx.text(1986.6, 7.0, "Gazli 1984: 7.0", fontsize=7, color=CREAM, ha="left", va="center", fontweight="bold")
cx.annotate("Tashkent 1966: 5.3", xy=(1966.3, 5.31), xytext=(1968.2, 5.86), fontsize=7, color=CREAM, fontweight="bold", ha="left",
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7, shrinkA=2, shrinkB=5))
cx.axvline(1990, color=MUTED, lw=0.8, ls=(0, (3, 3)))
legend_line(ax, 0.262, [(BLUE, "5.0 to 5.4"), (YELLOW, "5.5 to 5.9"), (ORANGE, "6.0 and more"), (MUTED, "dashed line: 1990, start of the counts below")])
finish(fig, ax, 0.232, [("205", "earthquakes of 4.0 or more since 1990;\n18 of them reached 5.0"), ("5.7", "the strongest since 1990: Uchqo'rg'on\n1995 and Bulung'ur 2013"),
                         ("49", "of the 205 near Gazli, the most active\narea, still shaking 50 years on")],
       "The strong earthquakes of the 1970s and 1980s have not come back, but the ground is not quiet:\nfive to six quakes of magnitude 4 or more a year.",
       "Source: US Geological Survey, ANSS Comprehensive Catalog (earthquake.usgs.gov), read 6 Dec 2026: events whose USGS place name is in Uzbekistan. USGS names the\nnearest town, so an epicentre near a border may be on the other side. Older magnitudes are often body- or surface-wave estimates. Tashkent 1966: 25 April in UTC.",
       "image.png")
