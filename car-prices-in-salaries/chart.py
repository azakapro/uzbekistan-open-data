import sys; sys.path.insert(0, "."); sys.path.insert(0, ".")
from poster import *
from data import *
M = [(n, p, p / WAGE) for n, p in CARS]
d = dict((n, m) for n, p, m in M); assert round(d["Cobalt"], 1) == 20.1 and round(d["Damas"], 1) == 10.7 and round(d["Tracker"], 1) == 27.3 and round(146100000 / WAGE_TASHKENT, 1) == 11.9
fig = new_poster()
header(fig, "A new Cobalt costs 20 months of the\naverage salary in Uzbekistan",
       "Starting price of every Chevrolet sold by UzAuto Motors, counted in months of the average monthly\nsalary (7.27 million soums, January-September 2026).",
       kicker="CHEVROLET.UZ  ·  PRICES OF 6 DEC 2026  ·  11 MODELS", title_size=26)
ax = full_ax(fig); X0, W, MX = 0.380, 0.420, 210; rows = []
for n, p, m in M:
    col = GREEN if m < 25 else (YELLOW if m < 70 else ORANGE)
    rows.append([("name", 0.062, n, YELLOW if n == "Cobalt" else None, "left", 0.008, 10), ("dim", 0.062, f"{p/1e6:,.1f} million soums".replace(".0 million", " million"), None, "left", -0.010, 7.4),
                 ("bar", X0, W * m / MX, col), ("val", X0 + W * m / MX + 0.010, f"{m:.1f}" if m < 100 else f"{m:.0f}")])
yend, rh = table_block(ax, [(0.062, "MODEL, STARTING PRICE", "left"), (X0, "MONTHS OF THE AVERAGE SALARY", "left")], rows)
legend_line(ax, yend - 0.012, [(GREEN, "under 25 months"), (YELLOW, "25 to 70"), (ORANGE, "over 100")])
finish(fig, ax, yend - 0.040, [("10.7", "months for a Damas, the cheapest\nnew car on the list"), ("11.9", "months for a Cobalt on the average\nTashkent salary (12.3 million soums)"),
                               ("204", "months, 17 years, for a Suburban:\n1.49 billion soums")],
       "On an average salary, the cheapest new sedan costs almost two years of full pay, before\nanything is spent on food or rent.",
       "Sources: chevrolet.uz, starting prices of 6 Dec 2026 (Onix: discounted price for full payment). Salary: National Statistics Committee, average monthly nominal wage,\nJanuary-September 2026: 7,274.1 thousand soums (Tashkent city 12,301 thousand), before tax; farms and small businesses are not included.",
       "image.png")
