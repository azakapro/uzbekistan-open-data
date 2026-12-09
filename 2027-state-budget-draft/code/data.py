# Figures from the draft law "On the State Budget of the Republic of Uzbekistan for 2027"
# Published by the Ministry of Economy and Finance on openbudget.uz, 9 Dec 2026:
# https://api-portal.gov.uz/uploads/3/2026/12/09/e283b5ab-51f8-0e62-22ab-7deca1557fec_media_.pdf
# Each row: values exactly as printed (billion soums unless stated), PDF page, the original line (for checking).

SOURCE_URL = "https://api-portal.gov.uz/uploads/3/2026/12/09/e283b5ab-51f8-0e62-22ab-7deca1557fec_media_.pdf"
NEWS_URL = ("https://new.openbudget.uz/uz/about/news/ozbekiston-respublikasining-2027-yil-ucun-ozbekiston-"
            "respublikasining-davlat-budjeti-togrisida-gi-qonuni-loyihasi-va-budjetnoma-islab-ciqildi-384")

# 1. Annex 1, page 14 (billion soums): state debt repayment, consolidated budget
DEBT = [  # year, repayment of state debt, printed text
    (2027, 43910.6, "43 910,6"), (2028, 69126.3, "69 126,3"), (2029, 94670.2, "94 670,2"),
]
DEBT_INTEREST_2027 = (27107.4599, "27 107 459,9", 43)  # annex 5, Ministry of Economy and Finance, million soums -> bn

# 2. AI and startups (million soums in the PDF -> billion here)
AI_STARTUPS = [  # label, group, bn, printed, page, who pays
    ("AI infrastructure and AI projects", "AI", 968.0, "968 000,0", 19, "Digital Technologies Development Fund"),
    ("Planned AI projects", "AI", 172.8572, "172 857,2", 19, "Digital Technologies Development Fund"),
    ("Startup and venture ecosystem", "Startups", 172.8572, "172 857,2", 19, "Digital Technologies Development Fund"),
    ("UzVC national venture fund (Kelajak tadbirkori)", "Startups", 150.0, "150 000,0", 43, "Ministry of Economy and Finance"),
    ("Taking 100 local startups international", "Startups", 74.0, "74 000,0", 45, "Ministry of Economy and Finance (redistributed)"),
    ("Four-stage startup ecosystem", "Startups", 50.0, "50 000,0", 43, "Ministry of Economy and Finance"),
    ("Subsidies for industrial startups", "Startups", 40.0, "40 000,0", 29, "Industrial Cooperation Development Fund"),
]
DIGITAL_FUND_LOANS = (968.0, "968 000,0", 18)  # "Жалб этиладиган кредитлар" in the fund's revenue

# 3. Fund for fighting non-communicable diseases (annex 3, pages 27-28), million soums -> billion
NCD_TOTAL = (4688.2375, "4 688 237,5")
NCD = [
    ("Tasks and functions of the fund (not itemised)", 1833.4395, "1 833 439,5"),
    ("National cancer programme", 981.2, "981 200,0"),
    ("Specialised outpatient care and surgery", 675.9, "675 900,0"),
    ("Children with spinal muscular atrophy", 236.25, "236 250,0"),
    ("Cancer control among women", 202.0, "202 000,0"),
    ("Blood diseases and blood cancers", 190.0, "190 000,0"),
    ("Children's blood-cancer unit, Samarkand", 170.045, "170 045,0"),
    ("Cancer care improvement", 146.0, "146 000,0"),
    ("Early detection of heart and stroke diseases", 108.0, "108 000,0"),
    ("Children with rare genetic diseases", 84.3, "84 300,0"),
    ("Computers and software for hospitals", 55.0, "55 000,0"),
    ("IT for the ambulance service", 6.103, "6 103,0"),
]

# 4. Regions, annex 6 (page 57) and annex 7 (page 58), billion soums
REGIONS = [  # name, own revenue*, spending**, regulating transfer from the republic budget
    ("Karakalpakstan", 3995.1, 7628.5, 3633.4),
    ("Andijan", 6239.5, 9549.6, 3310.1),
    ("Bukhara", 5969.6, 7265.3, 1295.7),
    ("Jizzakh", 3189.7, 5145.9, 1956.2),
    ("Kashkadarya", 6797.6, 8940.2, 2142.6),
    ("Navoi", 4904.1, 5018.5, 114.4),
    ("Namangan", 5407.7, 8477.2, 3069.5),
    ("Samarkand", 8369.8, 11343.6, 2973.8),
    ("Surkhandarya", 4457.4, 7454.4, 2997.0),
    ("Syrdarya", 2715.8, 3862.1, 1146.3),
    ("Tashkent region", 8838.9, 9165.2, 326.3),
    ("Fergana", 8126.5, 10884.1, 2757.6),
    ("Khorezm", 4218.2, 6333.3, 2115.1),
    ("Tashkent city", 12919.8, 13248.3, 328.5),
]
REGIONS_TOTAL = (86149.7, 114316.2, 28166.5)

# 5. Republic budget revenue forecast, annex 4 (page 30), billion soums
REVENUE_TOTAL = 329879.3
REVENUE = [
    ("VAT", 99312.3), ("Profit tax", 68287.9), ("Dividends", 39642.0),
    ("Other revenue and non-tax receipts", 38032.1), ("Subsoil use tax", 26141.1),
    ("Personal income tax", 24234.0), ("Excise tax", 19231.6), ("Customs duty", 14998.2),
]
