import sys; sys.path.insert(0, ".")
from poster import *
# Apple RSS feed "Top Free Apps", storefront uz, 50 results, feed updated Sun 6 Dec 2026 14:55:29 UTC (19:55 Tashkent). Groups are mine.
A = ["Uzum Market|S", "Uzum Bank|F", "Listee|", "ReelShort|", "DramaWave|", "Threads|", "Claude|A", "AI Catch|A", "MyGov|G", "CapCut|", "Zili|", "WB Taxi|", "ChatGPT|A", "payme|F",
     "VPN - Fast & Secure VPN|V", "Yandex Go|", "TBC Bank Uzbekistan|F", "Click SuperApp|F", "Soliq|G", "VPNIFY|V", "Google Maps|", "Gmail|", "Fasten|", "Alif|F", "WhatsApp|",
     "Google|", "JanaTube|", "Dona|S", "Themie|", "Alif Shop|S", "Korona|F", "Paynet|F", "OneID|G", "aka|", "Pinduoduo|S", "TikTok|", "Google Gemini|A", "Blackmagic Camera|",
     "OLX.uz|S", "OZON|S", "Capuz|", "xazna|F", "Quran Widgets|", "Edits|", "Ucell|", "Facebook|", "Anorbank|F", "EVOS.UZ|", "Avtoelon|S", "Thunder VPN|V"]
A = [a.split("|") for a in A]; assert len(A) == 50
G = {"F": ("money", GREEN), "S": ("shopping", YELLOW), "A": ("AI", PURPLE), "G": ("state service", BLUE), "V": ("VPN", ORANGE), "": ("", DIM)}
cnt = {k: sum(1 for a in A if a[1] == k) for k in G}; assert (cnt["F"], cnt["S"], cnt["A"], cnt["G"], cnt["V"]) == (9, 7, 4, 3, 3), cnt
pos = {a[0]: i + 1 for i, a in enumerate(A)}; assert (pos["Claude"], pos["ChatGPT"], pos["Google Gemini"]) == (7, 13, 37) and pos["Uzum Market"] == 1 and pos["Uzum Bank"] == 2
fig = new_poster()
header(fig, "The 50 most-downloaded iPhone apps\nin Uzbekistan: nine are for money",
       "Apple's chart of the most-downloaded free iPhone apps in Uzbekistan on 6 December 2026, all 50,\nwith the groups that come up most often.", kicker="APP STORE  ·  TOP 50 FREE APPS  ·  6 DEC 2026", title_size=26)
ax = full_ax(fig)
legend_line(ax, 0.778, [(GREEN, f"money: banks, wallets, transfers ({cnt['F']})"), (YELLOW, f"shopping ({cnt['S']})"), (PURPLE, f"AI ({cnt['A']})"), (BLUE, f"state services ({cnt['G']})"), (ORANGE, f"VPN ({cnt['V']})")])
for b in range(2):
    x0 = 0.045 + b * 0.462; rows = []
    for i in range(25):
        n, g = A[b * 25 + i]; lab, col = G[g]
        rows.append([("rank", x0 + 0.032, f"{b*25+i+1}", col if g else MUTED), ("name", x0 + 0.046, n, CREAM if g else TEXT, "left", 0, 8.2), ("dim", x0 + 0.436, lab, col, "right", 0, 7.0)])
    yend, rh = table_block(ax, [], rows, x0=x0, w=0.448)
finish(fig, ax, yend - 0.026, [("9 of 50", "apps move money: banks, wallets and\ntransfers. The largest group"), ("No. 1 and 2", "Uzum Market and Uzum Bank:\nboth from one company"),
                               ("7th", "Claude is the highest AI assistant.\nChatGPT is 13th, Gemini 37th")],
       "The phone in Uzbekistan is a wallet first: nine of the fifty most-downloaded apps move money,\nmore than shopping, AI or VPN apps.",
       "Source: Apple, Top Free Apps chart of the App Store in Uzbekistan (iPhone), feed updated 6 Dec 2026, 19:55 Tashkent time. The chart changes every day and covers\n"
       "iPhones only (16% of mobile web use in Uzbekistan, StatCounter, Nov 2026). The groups are my own, by what each app does; apps without a label are in none of the five.",
       "image.png")
