from simple import *
from data import REVENUE, REVENUE_TOTAL

assert abs(sum(v for _, v in REVENUE) - REVENUE_TOTAL) < 0.2
rows = [(n, 100 * v / REVENUE_TOTAL) for n, v in REVENUE]
assert [round(v) for _, v in rows] == [30, 21, 12, 12, 8, 7, 6, 5]
labels = {"VAT": "VAT (value added tax)", "Profit tax": "Profit tax on companies",
          "Dividends": "Dividends on state shares in companies", "Other revenue and non-tax receipts": "Other revenue and non-tax receipts",
          "Subsoil use tax": "Tax on mining (subsoil use)", "Personal income tax": "Personal income tax (most stays in local budgets)",
          "Excise tax": "Excise tax", "Customs duty": "Customs duty"}

fig, y = poster("VAT brings 30 of every 100\nsoums the budget collects",
                "Where the 2027 revenue of the republic budget (329.9 trillion soums) comes from,\n"
                "soums out of every 100. Local budgets are not included.", 5)
hbars(fig, [0.06, 0.125, 0.86, y - 0.16], [(labels[n], v) for n, v in rows], lambda v: f"{v:.0f}",
      [BLUE] + [LIGHTBLUE] * 7, xmax=36)
footer(fig, "Source: draft law on the State Budget for 2027, annex 4 (revenue forecast of the republic budget; local budgets\n"
            "not included). Shares calculated from the annex and rounded. Ministry of Economy and Finance, openbudget.uz, 9 Dec 2026.")
fig.savefig("out/B5_Where_Revenue_Comes_From_2027.png", facecolor=BG)
