import sys; sys.path.insert(0, ".")
from poster import *
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# English Wikipedia page views by people, 1 Jan - 30 Nov 2026 (Wikimedia REST API, read 6 Dec 2026).
# People who died before 1900 and whose birthplace is in today's Uzbekistan in BOTH Wikidata and the English article (157 candidates read).
R = [("Timur", "conqueror, founder of the Timurid Empire", "near Shahrisabz", 980757),
     ("Babur", "founder of the Mughal Empire", "Andijan", 554786),
     ("Avicenna (Ibn Sina)", "physician and philosopher", "Afshana, near Bukhara", 404444),
     ("Al-Khwarizmi", "mathematician", "Khwarazm", 313400),
     ("Muhammad al-Bukhari", "hadith scholar", "Bukhara", 146181),
     ("Al-Biruni", "scholar of many sciences", "Kath, Khwarazm", 143859),
     ("Shah Rukh", "Timurid ruler, son of Timur", "Samarkand", 75517),
     ("Umar Shaikh Mirza II", "ruler of Fergana, father of Babur", "Samarkand", 45777),
     ("Baha' al-Din Naqshband", "Sufi teacher", "near Bukhara", 26693),
     ("Al-Tirmidhi", "hadith scholar", "Termez", 26310)]
V = [r[3] for r in R]; assert V == sorted(V, reverse=True)
TASHKENT, SAMARKAND = 475107, 429537
assert V[0] > TASHKENT + SAMARKAND and round(V[0]/TASHKENT, 1) == 2.1
scholars = V[2] + V[3] + V[4] + V[5]; assert scholars == 1007884
ULUGH, NAVOI = 75343, 22985

fig = new_poster()
header(fig, "Born in today's Uzbekistan, read by\nthe world: Timur, Babur, Avicenna",
       "People born on the land of today's Uzbekistan before the modern age, by page views of their\n"
       "English Wikipedia articles from January to November 2026. The ten most read.",
       kicker="WIKIPEDIA  ·  PAGE VIEWS  ·  JANUARY–NOVEMBER 2026", title_size=26)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off"); ax.set_zorder(5)
XR, XN, XP, XB0, XB1, XV = 0.075, 0.088, 0.435, 0.620, 0.830, 0.940
yh = 0.778
for x, t, ha in ((XN, "NAME", "left"), (XP, "BORN IN", "left"), (XV, "PAGE VIEWS", "right")):
    ax.text(x, yh, t, fontsize=6.8, color=MUTED, fontweight="bold", ha=ha, va="center")
rh = 0.0465; ytop = 0.742
for i, (name, role, place, v) in enumerate(R):
    y = ytop - i*rh
    ax.add_patch(FancyBboxPatch((0.045, y - rh/2 + 0.003), 0.910, rh - 0.006, boxstyle="round,pad=0,rounding_size=0.006", fc=PANEL, ec="none", zorder=0))
    ax.text(XR, y, f"{i+1}", fontsize=9.2, color=YELLOW if i < 3 else MUTED, fontweight="bold", ha="right", va="center")
    ax.text(XN, y + 0.0078, name, fontsize=10.4, color=CREAM, fontweight="bold", va="center")
    ax.text(XN, y - 0.0102, role, fontsize=7.0, color=MUTED, va="center")
    ax.text(XP, y, place, fontsize=8.6, color=TEXT, va="center")
    ax.add_patch(FancyBboxPatch((XB0, y - 0.007), max(0.004, (XB1 - XB0)*v/V[0]), 0.014, boxstyle="round,pad=0,rounding_size=0.003", fc=GREEN if i < 3 else BLUE, ec="none", zorder=3))
    ax.text(XV, y, f"{v:,}", fontsize=10.6, color=CREAM, fontweight="bold", ha="right", va="center")
yend = ytop - 9*rh - rh/2
facts_row(ax, yend - 0.022, [("980,757", "views for Timur: more than the articles\non Tashkent and Samarkand together"),
                             ("1 million", "for four scholars together: Avicenna,\nal-Khwarizmi, al-Bukhari and al-Biruni"),
                             ("Not on the list", "Ulugh Beg (75,343 views) was born in Iran,\nAlisher Navoi (22,985) in Herat")])
BUKHARA = 202219; assert V[2] > BUKHARA and V[3] > BUKHARA
idea_strip(fig, "Avicenna and al-Khwarizmi were born more than a thousand years ago. Each is still read more than\nthe article on Bukhara.", y=0.094, h=0.050)
footer(fig, "Source: Wikimedia pageviews API, English Wikipedia, views by people (not bots), 1 Jan to 30 Nov 2026, read 6 Dec 2026. On the list: people who died before 1900 and whose\n"
            "birthplace lies in today's Uzbekistan according to both Wikidata and the English article (157 candidates). Early birthplaces are tradition more than record.")
out = "image.png"
fig.savefig(out, facecolor=BG); print(out, yend)
