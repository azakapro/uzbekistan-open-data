# Data for the circular Voronoi posts (V1-V3). Every number is copied from the source named.

# V1. Tax paid by foreign companies selling digital services in Uzbekistan, Jan-Sep 2026, billion soums.
# Source: Tax Committee press service, 2 Nov 2026, as published by UzA (national news agency) and spot.uz:
# https://uza.uz/ar/posts/ozbekistonda-apple-google-va-meta-9-oyda-153-mlrd-somdan-ortiq-soliq-toladi-video_933148
# https://www.spot.uz/oz/2026/11/02/big-tech-taxes/
DIGITAL_TOTAL = 232.8          # 109 companies
DIGITAL_TOTAL_2025 = 124.8     # Jan-Sep 2025
DIGITAL_COMPANIES = 109
DIGITAL_TOP10 = [("Apple", 54.2), ("Google", 52.6), ("Meta", 46.7), ("Valve", 22.8), ("Anthropic", 14.0),
                 ("OpenAI", 10.0), ("Midasbuy", 4.8), ("Booking.com", 4.2), ("TikTok", 2.4), ("Anysphere", 2.2)]

# V2. Tax breaks used in 2025 by recipient, billion soums (sum of column F "total benefit, thousand soums",
# by taxpayer number). Source: Tax Committee register of tax benefits for 2025 (12 months), annex 3 to order 29
# of 27 Jan 2025, Excel file https://old.soliq.uz/storage/files/March2026/000000009b2dcb1b019cc19b8e450016.xlsx
# linked in the Anti-Corruption Agency's Telegram post 4694 (t.me/antikor_uzb/4694). Read on 10 Dec 2026.
# Rows 6-289,571. The beneficiary column (persons' names) is not used.
BREAKS_TOTAL = 119079.7        # all rows
BREAKS_ZERO_VAT = 43990.7      # of which zero-rate VAT (column G)
BREAKS_RECIPIENTS = 143205     # number of users of tax benefits, Anti-Corruption Agency post 4694
BREAKS_TOP20 = [  # (name used on the chart, name in the register, TIN, billion soums, of which zero-rate VAT)
    ("Navoiy Mining (NMMC)", '"NAVOIY KON-METALLURGIYA KOMBINATI" AJ', "308425864", 16571.2, 15003.6),
    ("Olmaliq Mining (AMMC)", '"OLMALIQ KON-METALLURGIYA KOMBINATI" AKSIYADORLIK JAMIYATI', "202328794", 5316.4, 4255.8),
    ("Uzmilliybank", 'TIF "O`ZMILLIY BANK" AJ', "200836354", 3408.9, 8.8),
    ("Agrobank", '"AGROBANK" ATB', "207243390", 3137.8, 0.0),
    ("Uzbekistan GTL", '"UZBEKISTAN GTL" MCHJ', "207041936", 2867.5, 231.5),
    ("Uzbekistan Airways", '"UZBEKISTAN AIRWAYS" AJ', "306628114", 2406.5, 2103.3),
    ("Sanoat Qurilish Bank", '"O`ZBEKISTON SANOAT-QURILISH BANK" ATB', "200833707", 2202.3, 0.0),
    ("Ipoteka Bank", '"IPOTEKA-BANK" ATIB', "202858483", 1865.6, 10.8),
    ("Navoiyuran", '"NAVOIYURAN" DK', "201204514", 1726.7, 1711.3),
    ("Uzbekneftegaz", '"O`ZBEKNEFTGAZ" AJ', "200837914", 1665.5, 62.6),
    ("Xalq Banki", 'AT "XALQ BANKI"', "207215726", 1488.3, 15.5),
    ("TBC Bank", '"TBC BANK" ATB', "207318613", 1483.7, 0.0),
    ("Kapitalbank", '"KAPITALBANK" ATB', "207127843", 1421.7, 6.4),
    ("Hamkorbank", '"CHET EL KAPITALI ISHTIROKIDAGI "HAMKORBANK" ATB', "200242936", 1217.6, 0.0),
    ("Business Development Bank", "BIZNESNI RIVOJLANTIRISH BANKI AKSIYADORLIK TIJORAT BANKI", "206916313", 1146.2, 0.2),
    ("Uzbekistan Railways", '"O`ZBEKISTON TEMIR YO`LLARI" AJ', "201051951", 1137.6, 1118.6),
    ("Asakabank", '"DAVLAT AKSIYADORLIK TIJORAT BANKI ASAKA" AJ', "201589828", 928.1, 0.0),
    ("UzAuto Motors", '"UZAUTO MOTORS" AJ', "200244767", 898.9, 656.0),
    ("Apex Insurance", '"APEX  INSURANCE" AKSIYADORLIK JAMIYATI', "", 891.5, 0.0),
    ("Ipak Yo'li Bank", '"IPAK YO`LI" AITB', "", 861.3, 59.4),
]
BREAKS_TOP20_SUM = 52643.4      # computed in the browser from the register
BREAKS_NEXT = [("Asia Trans Gas", 860.4), ("Luxury Diamond", 811.8), ("Mikrokreditbank", 807.2),
               ("My Freighter", 660.2), ("Octobank", 655.0)]  # places 21-25, for the text only

# V3. Top 20 manufacturing taxpayers, Jan-Jun 2026, billion soums. Navoiy and Olmaliq combines not ranked.
# Source: Tax Committee infographic "2026-yil yanvar-iyun oylarida ishlab chiqarish sohasida eng ko'p soliq
# to'lagan TOP-20 korxona (mlrd so'mda)", republished by Kursiv Uzbekistan on 5 Aug 2026:
# https://uz.kursiv.media/uz/2026-08-05/olti-oyda-ishlab-chiqaruvchilar-811-trln-som-soliq-toladi/
# image https://cdn-uz.kursiv.media/wp-content/uploads/2026/08/photo_2026-08-05_09-48-32.jpg
MANUF_LEGAL_ENTITIES = 64551
MANUF_TURNOVER = 482271.1
MANUF_TAX = 81085.3
MANUF_BENEFITS = 24859.0
MANUF_TOP20_TAX = 11650.0      # 14.4% of MANUF_TAX
MANUF_TOP20 = [
    (1, "O'zbekneftgaz AJ", 1997.3), (2, "UZBAT AO AJ", 1539.6), (3, "UzAuto Motors AJ", 1158.8),
    (4, "Coca-Cola Ichimligi Uzbekiston, Ltd MChJ XK", 869.1), (5, "Buxoro neftni qayta ishlash zavodi MChJ", 717.5),
    (6, "Navoiyazot AJ", 708.5), (7, "Tashkent Tobacco MChJ", 625.7), (8, "Issiqlik elektr stansiyalari AJ", 536.5),
    (9, "Shurtan gaz kimyo majmuasi MChJ", 531.2), (10, "Navoiy issiqlik elektr stansiyasi AJ", 442.9),
    (11, "Uzbekistan GTL MChJ", 362.0), (12, "Multinational Mine Group MChJ XK", 332.1),
    (13, "Taxiatosh issiqlik elektr stansiyasi AJ", 262.1), (14, "International Beverages Tashkent MChJ XK", 257.1),
    (15, "O'zbekgidroenergo AJ", 255.3), (16, "O'zbekiston metallurgiya kombinati AJ", 236.6),
    (17, "O'zbekiston milliy elektr tarmoqlari AJ", 235.5), (18, "Uzcarlsberg MChJ XK AJ", 201.5),
    (19, "BYD Uzbekistan Factory MChJ QK", 196.6), (20, "Uz-Kor Gas Chemical MChJ QK", 184.1),
]
