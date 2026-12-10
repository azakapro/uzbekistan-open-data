import sys; sys.path.insert(0, ".")
from poster import *
# UNESCO World Heritage Centre, Uzbekistan (whc.unesco.org/en/statesparties/uz), page as of 5 Dec 2026: 8 properties, 30 sites on the Tentative List.
S = [(1990, "Itchan Kala", "cultural"), (1993, "Historic Centre of Bukhara", "cultural"), (2000, "Historic Centre of Shakhrisyabz", "cultural"), (2001, "Samarkand, Crossroad of Cultures", "cultural"),
     (2016, "Western Tien-Shan", "natural"), (2023, "Silk Roads: Zarafshan-Karakum Corridor", "cultural"), (2023, "Cold Winter Deserts of Turan", "natural"), (2026, "Tashkent Modernist Architecture", "cultural")]
T = [(1996, "Complex of Sheikh Mukhtar-Vali"), (1996, "Khanbandi (dam)"), (1996, "Ak Astana-baba (mausoleum)"), (2008, "Kanka"), (2008, "Shahruhiya"), (2008, "Abdulkhan Bandi Dam"),
     (2008, "Arab-Ata Mausoleum"), (2008, "Historic Center of Qoqon"), (2008, "Ahsiket"), (2008, "Ancient Pap"), (2008, "Andijon"), (2008, "Siypantosh Rock Paintings"),
     (2008, "Ancient Termiz"), (2008, "Zarautsoy Rock Paintings"), (2008, "Khazarasp"), (2008, "Desert Castles of Ancient Khorezm"), (2010, "Silk Roads Sites in Uzbekistan"),
     (2021, "Tashkent makhallas"), (2023, "Silk Roads: Fergana-Syrdarya Corridor"), (2024, "Zomin Mountains"), (2024, "Hisor Mountains"), (2024, "Shokhimardon Mountains"),
     (2024, "Sarmishsay petroglyphs"), (2024, "Boysun"), (2024, "Kuhitang Mountains"), (2024, "Nurota Mountains"), (2025, "Karst, Canyons and Caves of Kugitang"),
     (2025, "Chilpik the Tower of Silence"), (2025, "Ancient towns and fortresses of the Aral Sea region"), (2026, "Koktepa: early urban centre of the Zarafshan Valley")]
assert len(S) == 8 and len(T) == 30 and sum(1 for s in S if s[2] == "natural") == 2
by = lambda y: sum(1 for t in T if t[0] == y)
assert by(2008) == 13 and by(2024) == 7 and by(2024) + by(2025) + by(2026) == 11 and sum(1 for t in T if t[0] == 2024 and "Mountains" in t[1]) == 5
fig = new_poster()
header(fig, "Uzbekistan has 8 World Heritage sites.\n30 more places are waiting",
       "The eight sites inscribed by UNESCO, and the 30 places Uzbekistan has put on its tentative list:\nthe list a country must enter a place on before it can nominate it.", kicker="UNESCO WORLD HERITAGE  ·  8 SITES  ·  30 WAITING", title_size=26)
ax = full_ax(fig)
rows = [[("name", 0.062, f"{y}", YELLOW if y == 2026 else CREAM, "left", 0, 9), ("name", 0.125, n, YELLOW if y == 2026 else CREAM, "left", 0, 9), ("dim", 0.940, k, GREEN if k == "natural" else MUTED, "right", 0, 7.6)] for y, n, k in S]
y1, rh = table_block(ax, [(0.062, "ON THE LIST SINCE", "left"), (0.940, "TYPE", "right")], rows, top=0.766, bot=0.548)
ax.text(0.062, y1 - 0.018, "WAITING: THE 30 PLACES ON THE TENTATIVE LIST, BY THE YEAR UNESCO SHOWS", fontsize=6.8, color=MUTED, fontweight="bold", va="center")
for b in range(2):
    x0 = 0.045 + b * 0.462
    rows = [[("dim", x0 + 0.017, f"{y}", GREEN if y >= 2024 else MUTED, "left", 0, 7.0), ("txt", x0 + 0.060, n, TEXT, "left", 0, 7.3)] for y, n in T[b*15:(b+1)*15]]
    yend, rh = table_block(ax, [], rows, top=y1 - 0.034, bot=0.257, x0=x0, w=0.448)
finish(fig, ax, yend - 0.026, [("2026", "Tashkent's modernist architecture\nbecame the eighth site"), ("13 of 30", "have been on the tentative list\nsince 2008"),
                               ("11", "places were added in 2024–2026.\nFive of them are mountain ranges")],
       "Five of the seven places added in 2024 are mountain ranges. After the Silk Road cities,\nUzbekistan is putting its nature forward.",
       "Source: UNESCO World Heritage Centre, Uzbekistan (whc.unesco.org/en/statesparties/uz), page as of 5 Dec 2026. Western Tien-Shan, the Zarafshan-Karakum Corridor\n"
       "and the Cold Winter Deserts of Turan are shared with neighbouring countries. One long name on the tentative list is shortened (Koktepa).",
       "image.png")
