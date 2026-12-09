from simple import *
from data import AI_STARTUPS

ai = sum(r[2] for r in AI_STARTUPS if r[1] == "AI")
st = sum(r[2] for r in AI_STARTUPS if r[1] == "Startups")
tot = ai + st
assert round(ai) == 1141 and round(st) == 487 and round(tot / 1000, 1) == 1.6
rows = sorted(AI_STARTUPS, key=lambda r: -r[2])

fig, y = poster("1.6 trillion soums for AI\nand startups in the 2027 budget",
                f"Budget lines named for AI or startups, billion soums.\n"
                f"Blue: AI, {ai:,.0f} billion.   Green: startups, {st:,.0f} billion.", 2)
hbars(fig, [0.06, 0.135, 0.86, y - 0.175], [(r[0], r[2]) for r in rows],
      lambda v: f"{v:,.0f}", [BLUE if r[1] == "AI" else GREEN for r in rows], xmax=1150)
footer(fig, "Source: draft law on the State Budget for 2027, annex 3 (Digital Technologies Development Fund, Industrial\n"
            "Cooperation Development Fund) and annex 5 (Ministry of Economy and Finance); openbudget.uz, 9 Dec 2026.\n"
            "Not shown: 20 billion for AI, digital tools and energy audits at building-materials plants (mixed purpose).")
fig.savefig("out/B2_AI_and_Startups_2027.png", facecolor=BG)
