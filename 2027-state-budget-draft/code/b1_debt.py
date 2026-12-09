from simple import *
from data import DEBT, DEBT_INTEREST_2027

vals = [v / 1000 for _, v, _ in DEBT]
assert [round(v, 1) for v in vals] == [43.9, 69.1, 94.7]
ratio = DEBT[2][1] / DEBT[0][1]
assert round(ratio, 1) == 2.2

fig, y = poster("Uzbekistan's debt repayments\nmore than double by 2029",
                "Planned repayments of state debt, trillion soums. Interest comes on top:\n27.1 trillion soums in 2027.", 1)
ax = fig.add_axes([0.08, 0.12, 0.84, y - 0.17])
ax.set_facecolor(BG)
cols = [LIGHTBLUE, "#6B97E2", BLUE]
for i, (v, c) in enumerate(zip(vals, cols)):
    ax.bar(i, v, width=0.58, color=c)
    ax.text(i, v + 2.2, f"{v:.1f}".replace(".", "."), ha="center", va="bottom", fontsize=30, fontweight="bold", color=INK)
    ax.text(i, -4.5, str(DEBT[i][0]), ha="center", va="top", fontsize=16, color=INK, fontweight="bold")
ax.set_xlim(-0.5, 2.5); ax.set_ylim(-14, 112)
ax.axhline(0, color=INK, lw=1.2)
ax.axis("off")
ax.text(2, -10.5, f"{ratio:.1f}× the 2027 amount", ha="center", va="top", fontsize=12, color=BLUE, fontweight="bold")
footer(fig, "Source: draft law on the State Budget for 2027, annex 1 (line X, repayment of state debt) and annex 5;\n"
            "Ministry of Economy and Finance, published on openbudget.uz on 9 Dec 2026. 2028–2029 are budget targets.")
fig.savefig("out/B1_Debt_Repayments_2027_2029.png", facecolor=BG)
