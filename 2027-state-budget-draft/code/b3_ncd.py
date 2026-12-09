from simple import *
from data import NCD, NCD_TOTAL

d = {n: v for n, v, _ in NCD}
assert round(sum(d.values()), 4) == NCD_TOTAL[0]
groups = [
    ("Cancer care (5 programmes)", ["National cancer programme", "Cancer control among women", "Blood diseases and blood cancers",
                                     "Children's blood-cancer unit, Samarkand", "Cancer care improvement"]),
    ("Specialised outpatient care and surgery", ["Specialised outpatient care and surgery"]),
    ("Children with rare and genetic diseases (incl. SMA)", ["Children with spinal muscular atrophy", "Children with rare genetic diseases"]),
    ("Early detection of heart disease and stroke", ["Early detection of heart and stroke diseases"]),
    ("Computers and IT for hospitals and ambulances", ["Computers and software for hospitals", "IT for the ambulance service"]),
    ("Not itemised in the draft law", ["Tasks and functions of the fund (not itemised)"]),
]
used = [m for _, ms in groups for m in ms]
assert sorted(used) == sorted(d) and len(used) == len(set(used))
rows = [(g, sum(d[m] for m in ms)) for g, ms in groups]
assert [round(v) for _, v in rows] == [1689, 676, 321, 108, 61, 1833]
assert round(sum(v for _, v in rows), 4) == NCD_TOTAL[0]

fig, y = poster("Taxes on soda, tobacco and alcohol:\n4.7 trillion soums for health",
                "Excise on sugary drinks, chips, tobacco and alcohol goes to a health fund in 2027.\nHow the fund plans to spend it, billion soums. Cancer care is the biggest item.", 3)
hbars(fig, [0.06, 0.13, 0.86, y - 0.17], rows, lambda v: f"{v:,.0f}",
      [RED, "#E58A84", "#E58A84", "#E58A84", "#E58A84", GREY], xmax=2150)
footer(fig, "Source: draft law on the State Budget for 2027, annex 3, item 24: excise on sweetened drinks, chips, tobacco, alcohol,\n"
            "beer and energy drinks goes to the fund. Groups combine the fund's 12 lines. Ministry of Economy and Finance, 9 Dec 2026.")
fig.savefig("out/B3_Sin_Taxes_for_Health_2027.png", facecolor=BG)
