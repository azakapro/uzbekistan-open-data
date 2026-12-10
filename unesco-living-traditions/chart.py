import sys; sys.path.insert(0, ".")
from poster import *
# UNESCO Intangible Cultural Heritage, elements on the lists, Uzbekistan (ich.unesco.org/en/state/uzbekistan-UZ), page as of 27 Nov 2026. Groups are mine.
E = [(2008, "Shashmaqom music", "M", "R"), (2008, "Cultural space of Boysun District", "P", "R"), (2009, "Katta Ashula", "M", "R"), (2014, "Askiya, the art of wit", "W", "R"),
     (2016, "Palov culture and tradition", "F", "R"), (2017, "Margilan Crafts Development Centre: atlas and adras", "C", "G"), (2019, "Khorazm dance, Lazgi", "M", "R"),
     (2020, "Art of miniature", "C", "R"), (2021, "Bakhshi art", "M", "R"), (2022, "Sericulture and traditional production of silk", "C", "R"),
     (2022, "Telling tradition of Nasreddin Hodja anecdotes", "W", "R"), (2023, "Ceramic arts in Uzbekistan", "C", "R"), (2023, "Iftar and its socio-cultural traditions", "F", "R"),
     (2023, "Art of illumination (naqqoshlik)", "C", "R"), (2024, "Navruz", "F", "R"), (2024, "Art of crafting and playing rubab", "M", "R"),
     (2025, "Making Kyrgyz, Kazakh and Karakalpak yurts", "C", "R"), (2025, "Art of crafting and playing kobyz", "M", "U")]
K = {"M": ("music and dance", BLUE), "C": ("crafts", YELLOW), "F": ("food and customs", GREEN), "W": ("words and humour", PURPLE), "P": ("a place", ORANGE)}
L = {"R": "Representative List", "U": "Urgent Safeguarding List", "G": "Good Safeguarding Practices"}
c = {k: sum(1 for e in E if e[2] == k) for k in K}; l = {k: sum(1 for e in E if e[3] == k) for k in L}
assert len(E) == 18 and (c["M"], c["C"], c["F"], c["W"], c["P"]) == (6, 6, 3, 2, 1) and (l["R"], l["U"], l["G"]) == (16, 1, 1)
fig = new_poster()
header(fig, "Plov, askiya, lazgi: Uzbekistan's 18\nliving traditions on UNESCO's lists",
       "Every element of Uzbekistan on UNESCO's lists of intangible cultural heritage, in the order\nUNESCO dates them.", kicker="UNESCO  ·  LIVING HERITAGE  ·  18 ELEMENTS", title_size=26)
ax = full_ax(fig); rows = []
for y, n, k, li in E:
    lab, col = K[k]
    rows.append([("dim", 0.062, f"{y}", MUTED, "left", 0, 7.6), ("name", 0.112, n, None, "left", 0, 8.6), ("txt", 0.585, "■", col, "left", 0, 6.5), ("txt", 0.600, lab, TEXT, "left", 0, 7.6),
                 ("dim", 0.940, L[li], MUTED if li == "R" else CREAM, "right", 0, 7.0)])
yend, rh = table_block(ax, [(0.062, "YEAR", "left"), (0.112, "ELEMENT", "left"), (0.585, "KIND", "left"), (0.940, "UNESCO LIST", "right")], rows)
finish(fig, ax, yend - 0.026, [("18", "elements of Uzbekistan on UNESCO's\nlists of living heritage"), ("6 + 6", "six are music and dance,\nsix are crafts"),
                               ("2016", "the year plov joined the list as\n“Palov culture and tradition”")],
       "Heritage is also what people still do: sing, weave, joke and cook. Each of these 18 was put forward\nby Uzbekistan, alone or together with its neighbours.",
       "Source: UNESCO, Intangible Cultural Heritage, elements on the lists for Uzbekistan (ich.unesco.org), page as of 27 Nov 2026. The year is the one UNESCO shows;\n"
       "for an element shared by several countries it can be the year of the latest extension. Some names are shortened. The five kinds are my own grouping.",
       "image.png")
