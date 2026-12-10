import sys
sys.path.insert(0, ".")
import matplotlib.pyplot as plt
import vlib as V
import os
import math


def n0(v):
    return f"{math.floor(v + 0.5):,}"


import importlib.util as _u
_s = _u.spec_from_file_location('vdata', 'data.py')
D = _u.module_from_spec(_s); _s.loader.exec_module(D)

BG, INK, TEXT, MUTED, LINE = V.simple.BG, V.simple.INK, V.simple.TEXT, V.simple.MUTED, V.simple.LINE
BLUE, RED = "#2F6FD6", "#D2483F"
VIOLET, AQUA, AMBER, GREEN, ORANGE = "#6A4CE2", "#1F9580", "#E3A22B", "#3A9E6B", "#D9822B"
GREY = "#CFCABF"
AUTHOR = "Your name  ·  your link"  # footer text printed on the image


def poster(kicker, title, subtitle):
    fig = plt.figure(figsize=(8, 10), dpi=250)
    fig.patch.set_facecolor(BG)
    fig.text(0.06, 0.955, kicker, fontsize=9, color=BLUE, fontweight="bold", va="top")
    fig.text(0.06, 0.925, title, fontsize=27, color=INK, fontweight="bold", va="top", linespacing=1.0)
    y = 0.925 - 0.043 * (title.count("\n") + 1) - 0.016
    fig.text(0.06, y, subtitle, fontsize=11.5, color=TEXT, va="top", linespacing=1.45)
    return fig, y - 0.022 * (subtitle.count("\n") + 1)


def footer(fig, line):
    top = 0.082 + 0.019 * (line.count("\n") - 1)
    fig.add_artist(plt.Line2D([0.06, 0.94], [top, top], color=LINE, lw=0.9))
    fig.text(0.06, top - 0.011, line, fontsize=7.6, color=MUTED, va="top", linespacing=1.45)
    fig.text(0.06, 0.027, "Data and code: github.com/azakapro/uzbekistan-open-data   ·   " + AUTHOR,
             fontsize=7.6, color=MUTED, va="top")
    return top


def circle_rect(top, bottom):
    """Square axes for the circle between top and bottom (figure fractions), centred, with room for labels."""
    h = (top - bottom)
    side_in = h * 10          # inches (fig is 8 x 10)
    side_in = min(side_in, 8 * 0.88)
    w = side_in / 8
    hh = side_in / 10
    return [0.5 - w / 2, bottom + (h - hh) / 2, w, hh]


def render(name, kicker, title, subtitle, groups, fmt, source, seed=3, shrink=0.92, min_size=10):
    best = None
    for sd in ([seed] if os.environ.get('VDEBUG') else [seed] + list(range(11, 160))):
        fig, y = poster(kicker, title, subtitle)
        ftop = footer(fig, source)
        rect = circle_rect(y - 0.004, ftop + 0.004)
        cx, cy = rect[0] + rect[2] / 2, rect[1] + rect[3] / 2
        rect = [cx - rect[2] * shrink / 2, cy - rect[3] * shrink / 2, rect[2] * shrink, rect[3] * shrink]
        ax, leaves, err, missing = V.draw(fig, rect, groups, fmt, seed=sd, ylim=(ftop, y), min_size=min_size)
        if not missing:
            out = f"local_file"
            fig.savefig(out, facecolor=BG)
            plt.close(fig)
            print(name, "seed", sd, "area error %.2f%%" % (err * 100), "all labels placed")
            return leaves
        plt.close(fig)
        print(name, "seed", sd, "missing", missing)
    raise SystemExit("no layout with all labels")


def v1(seed=3):
    t = dict(D.DIGITAL_TOP10)
    shown = ["Apple", "Google", "Meta", "Anthropic", "OpenAI", "Valve"]
    other = round(D.DIGITAL_TOTAL - sum(t[k] for k in shown), 1)
    groups = [
        dict(name="Apps and ads", color=BLUE, items=[("Apple", t["Apple"]), ("Google", t["Google"]),
                                                     ("Meta", t["Meta"])]),
        dict(name="AI", color=VIOLET, items=[("Anthropic", t["Anthropic"]), ("OpenAI", t["OpenAI"])]),
        dict(name="Games", color=ORANGE, items=[("Valve", t["Valve"])]),
        dict(name="Others", color=GREY, txt=INK, outer=False,
             items=[("103 other companies", other)]),
    ]
    return render("V1_Digital_Tax", "FOREIGN DIGITAL COMPANIES IN UZBEKISTAN",
                  "Apple, Google and Meta pay\n2 of every 3 soums",
                  "Tax paid by the 109 foreign companies that sell digital services in Uzbekistan,\n"
                  "January–September 2026, billion soums. Total: 232.8 billion, up 86.5% in a year.",
                  groups, lambda v: f"{v:.1f}",
                  "Source: Tax Committee of Uzbekistan, press release of 2 November 2026 (top 10 companies and total),\n"
                  "published by UzA and Spot. Other companies include Midasbuy 4.8, Booking.com 4.2, TikTok 2.4 and Anysphere 2.2.", seed=seed)


def v2(seed=3):
    b = {x[0]: x[3] for x in D.BREAKS_TOP20}
    more = ["SQB_", "Ipoteka Bank", "Xalq Banki", "TBC Bank", "Kapitalbank", "Hamkorbank", "Business Development Bank",
            "Asakabank", "Ipak Yo'li Bank", "Apex Insurance"]
    b["SQB_"] = b["Sanoat Qurilish Bank"]
    rest = round(D.BREAKS_TOTAL - sum(x[3] for x in D.BREAKS_TOP20), 1)
    groups = [
        dict(name="Everyone else", color=GREY, txt=INK, outer=False,
             items=[("All other recipients", rest)]),
        dict(name="Mining", color=ORANGE, items=[
            ("Navoiy Mining (NMMC)", b["Navoiy Mining (NMMC)"]),
            ("Olmaliq Mining (AMMC) and Navoiyuran", round(b["Olmaliq Mining (AMMC)"] + b["Navoiyuran"], 1))]),
        dict(name="Banks and insurance", color=BLUE, items=[
            ("Uzmilliybank", b["Uzmilliybank"]), ("Agrobank", b["Agrobank"]),
            ("9 more banks and Apex Insurance", round(sum(b[k] for k in more), 1))]),
        dict(name="Others in the top 20", color=AQUA, items=[
            ("Uzbekistan GTL", b["Uzbekistan GTL"]),
            ("Uzbekistan Airways, Uzbekneftegaz, Railways, UzAuto",
             round(b["Uzbekistan Airways"] + b["Uzbekneftegaz"] + b["Uzbekistan Railways"] + b["UzAuto Motors"], 1))]),
    ]
    return render("V2_Tax_Breaks", "TAX BREAKS IN UZBEKISTAN, 2025",
                  "20 companies got 44% of\nall tax breaks in 2025",
                  "Tax breaks used in 2025, billion soums. All: 119,080 billion, used by about 143,000 businesses.\n"
                  "44,000 billion of it is zero-rate VAT on exports and international transport.",
                  groups, n0,
                  "Source: Tax Committee, register of tax benefits for 2025 (Excel, linked by the Anti-Corruption Agency,\n"
                  "Telegram post 4694), summed by company. Customs breaks (59.1 trillion soums) not included. 9 more banks: Sanoat\n"
                  "Qurilish, Ipoteka, Xalq, TBC, Kapital, Hamkor, Business Development, Asaka, Ipak Yo'li.", seed=seed, min_size=9)


def v3(seed=3):
    m = {r[1]: r[2] for r in D.MANUF_TOP20}
    s = lambda *ks: round(sum(m[k] for k in ks), 1)
    groups = [
        dict(name="Oil, gas and chemicals", color=RED, items=[
            ("Uzbekneftegaz", m["O'zbekneftgaz AJ"]), ("Bukhara refinery", m["Buxoro neftni qayta ishlash zavodi MChJ"]),
            ("Navoiyazot", m["Navoiyazot AJ"]), ("Shurtan Gas Chemical", m["Shurtan gaz kimyo majmuasi MChJ"]),
            ("Uzbekistan GTL and Uz-Kor Gas Chemical", s("Uzbekistan GTL MChJ", "Uz-Kor Gas Chemical MChJ QK"))]),
        dict(name="Tobacco and drinks", color=BLUE, items=[
            ("UzBAT", m["UZBAT AO AJ"]), ("Coca-Cola Uzbekistan", m["Coca-Cola Ichimligi Uzbekiston, Ltd MChJ XK"]),
            ("Tashkent Tobacco", m["Tashkent Tobacco MChJ"]),
            ("International Beverages and Uzcarlsberg",
             s("International Beverages Tashkent MChJ XK", "Uzcarlsberg MChJ XK AJ"))]),
        dict(name="Power", color=AQUA, items=[
            ("Thermal Power Plants", m["Issiqlik elektr stansiyalari AJ"]),
            ("Navoiy power plant", m["Navoiy issiqlik elektr stansiyasi AJ"]),
            ("Takhiatash plant, Uzbekhydroenergo, National Grid",
             s("Taxiatosh issiqlik elektr stansiyasi AJ", "O'zbekgidroenergo AJ", "O'zbekiston milliy elektr tarmoqlari AJ"))]),
        dict(name="Cars", color=VIOLET, items=[("UzAuto Motors", m["UzAuto Motors AJ"]),
                                                ("BYD", m["BYD Uzbekistan Factory MChJ QK"])]),
        dict(name="Metals", color=ORANGE, items=[
            ("Multinational Mine Group and Uzmetkombinat",
             s("Multinational Mine Group MChJ XK", "O'zbekiston metallurgiya kombinati AJ"))]),
    ]
    return render("V3_Industry_Taxpayers", "WHO PAYS TAX IN UZBEK INDUSTRY",
                  "Gas, cigarettes and drinks pay\nthe most tax in industry",
                  "Tax paid by the 20 biggest manufacturing taxpayers, January–June 2026, billion soums.\n"
                  "Together: 11,650 billion, 14.4% of the tax paid by all 64,551 manufacturers.",
                  groups, n0,
                  "Source: Tax Committee of Uzbekistan, infographic \"Top 20 taxpayers in manufacturing, January–June 2026\"\n"
                  "(published 5 August 2026). The Navoiy and Olmaliq mining combines are not included in the ranking.",
                  seed=seed)


if __name__ == "__main__":
    import os
    os.makedirs("local_file", exist_ok=True)
    which = sys.argv[1:] or ["v1", "v2", "v3"]
    for w in which:
        globals()[w]()
