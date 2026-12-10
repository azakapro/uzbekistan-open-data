import sys, json; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
G = json.load(open("local_file")); U = {int(k): v for k, v in G["UZB"].items()}
assert U[2016] == 3082.3 and U[2018] == 1877.7 and U[2026] == 4575.1 and U[2031] == 7126.5 and round((1 - U[2018] / U[2015]) * 100) == 40
assert min(y for y in U if y > 2017 and U[y] > U[2015]) == 2024 and round(G["KAZ"]["2026"] / U[2026], 1) == 4.2
fig = new_poster()
header(fig, "In dollars, Uzbekistan's GDP per person\nfell 40% in 2017-18. Now it is $4,575",
       "Gross domestic product per person in current US dollars, 1992 to 2026, and the IMF's projection\nto 2031. Central Asian neighbours in 2026 on the right.",
       kicker="IMF WORLD ECONOMIC OUTLOOK  ·  OCTOBER 2026", title_size=26)
ax = full_ax(fig)
cx = fig.add_axes([0.085, 0.335, 0.600, 0.420]); cx.set_facecolor(PANEL)
for s in cx.spines.values(): s.set_visible(False)
ys = sorted(U); hist = [y for y in ys if y <= 2025]; proj_ = [y for y in ys if y >= 2025]
cx.bar(hist, [U[y] for y in hist], color=[YELLOW if y in (2017, 2018) else BLUE for y in hist], width=0.75)
cx.bar(proj_[1:], [U[y] for y in proj_[1:]], color=[GREEN if y == 2026 else "#2F4A3A" for y in proj_[1:]], width=0.75)
cx.set_xlim(1991, 2032); cx.set_ylim(0, 7800); cx.tick_params(colors=MUTED, labelsize=7); cx.grid(axis="y", color=LINE, lw=0.5); cx.set_axisbelow(True)
cx.set_yticks([0, 2000, 4000, 6000]); cx.set_yticklabels(["0", "$2,000", "$4,000", "$6,000"]); cx.set_xticks([1992, 2000, 2008, 2016, 2026, 2031])
for y, lab in [(2015, "\\$3,126"), (2018, "\\$1,878"), (2026, "\\$4,575"), (2031, "\\$7,127")]:
    cx.text(y + (1.0 if y == 2018 else 0), U[y] + 180, lab, ha="center", fontsize=7.2, color=CREAM, fontweight="bold")
rows = [("Kazakhstan", 19311.2), ("Turkmenistan", 12290.8), ("Uzbekistan", 4575.1), ("Kyrgyzstan", 3620.2), ("Tajikistan", 2005.0)]
ax.text(0.715, 0.766, "2026, US$ PER PERSON", fontsize=6.8, color=MUTED, fontweight="bold")
for i, (c, v) in enumerate(rows):
    y = 0.712 - i * 0.086
    ax.add_patch(FancyBboxPatch((0.705, y - 0.034), 0.250, 0.072, boxstyle="round,pad=0,rounding_size=0.006", fc=PANEL, ec="none"))
    ax.text(0.720, y + 0.012, c, fontsize=9, color=YELLOW if c == "Uzbekistan" else CREAM, fontweight="bold", va="center")
    ax.text(0.720, y - 0.014, f"\\${v:,.0f}", fontsize=12, color=YELLOW if c == "Uzbekistan" else TEXT, fontweight="bold", va="center")
legend_line(ax, 0.288, [(BLUE, "IMF data"), (YELLOW, "2017-2018: the fall after the soum was floated"), (GREEN, "2026 estimate"), ("#2F4A3A", "projection to 2031")])
finish(fig, ax, 0.252, [("2024", "the first year above the 2015 level\nagain: \\$3,232 against \\$3,126"), ("+7.8%", "real growth in 2026 (IMF estimate).\nKyrgyzstan 9.0%, Kazakhstan 4.4%"),
                         ("4.2x", "Kazakhstan's GDP per person\nagainst Uzbekistan's in 2026")],
       "The 2017 currency reform cut the dollar figure by 40% in two years; it took until 2024 to recover.\nAt the IMF's projected pace it passes \\$7,000 by 2031.",
       "Source: IMF, World Economic Outlook database, October 2026 (imf.org/external/datamapper), read 6 Dec 2026: GDP per capita in current US dollars and real GDP growth.\nFigures for 2026 and later are IMF estimates and projections. Converted at each country's exchange rate; differences in prices between countries are not adjusted.",
       "image.png")
