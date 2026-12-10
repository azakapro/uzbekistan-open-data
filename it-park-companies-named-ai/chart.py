import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
N26 = IT_BY_YEAR[2026]; AI26 = IT_AI_BY_YEAR[2026]
assert (len(IT_AI), AI26, IT_AI_BY_YEAR[2025]) == (110, 71, 25) and round(AI26 / N26 * 100, 1) == 3.7 and round(IT_AI_BY_YEAR[2024] / IT_BY_YEAR[2024] * 100, 1) == 1.6
assert round(N26 / IT_TOTAL * 100) == 44 and dict(IT_WORDS)["DISPATCH"] == 33 and dict(IT_WORDS)["TRUCKING"] == 25
COL = lambda y: YELLOW if y == "2026" else (GREEN if y == "2025" else BLUE)
fig = new_poster()
header(fig, "110 IT Park companies have “AI” in\ntheir name. 71 of them joined in 2026",
       "Every company in IT Park's register of residents whose name contains the word AI, with the year it\nentered the register. 4,304 companies are on the register; read on 6 December 2026.",
       kicker="IT PARK  ·  REGISTER OF RESIDENTS  ·  6 DEC 2026", title_size=26)
ax = full_ax(fig)
legend_line(ax, 0.778, [(YELLOW, f"entered in 2026: {AI26}"), (GREEN, f"2025: {IT_AI_BY_YEAR[2025]}"), (BLUE, "2021-2024: 14")])
ncol, nrow = 4, 28; top, rh = 0.757, 0.0175; xs = [0.045 + i * 0.2275 for i in range(ncol)]
ax.add_patch(FancyBboxPatch((0.045, top - nrow * rh - 0.006), 0.910, nrow * rh + 0.012, boxstyle="round,pad=0,rounding_size=0.006", fc=PANEL, ec="none", zorder=0))
for i, (d, name) in enumerate(IT_AI):
    c, r = divmod(i, nrow); y = top - r * rh - rh / 2 + 0.003
    ax.text(xs[c] + 0.012, y, "●", fontsize=5.2, color=COL(d[:4]), va="center")
    ax.text(xs[c] + 0.026, y, name.title().replace("Ai", "AI").replace("Hr ", "HR ").replace("Gpt", "GPT").replace("Tdi", "TDI").replace("Eps", "EPS").replace("Pfc", "PFC").replace("Avm", "AVM").replace("Bhgroup", "BHgroup"), fontsize=6.9, color=CREAM if d[:4] == "2026" else TEXT, va="center")
yend = top - nrow * rh - 0.006
finish(fig, ax, yend - 0.026, [("1.6% → 3.7%", "share of new residents with AI in the name:\n2024 → 2026"), ("1,908", "of the 4,304 companies on the register\nentered it in 2026: 44%"),
                               ("33 + 25", "names with DISPATCH or TRUCKING.\nAI is as common as SOFT: 110 each")],
       "AI went from a rare word to a common one in company names in two years. The name says what a\ncompany wants to be; it does not show what it builds.",
       "Source: IT Park Uzbekistan, Unified register of residents (it-park.uz), read 6 Dec 2026, last entry 13 Nov 2026. Counted: names where AI stands as a separate word (Robotic-AI,\nSota-AI included). Companies that have left IT Park are not on today's register, so the earlier years show only those still there. Legal forms are left out of the names.",
       "image.png")
