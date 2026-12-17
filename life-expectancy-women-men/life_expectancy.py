# National Statistics Committee, SIAT open data: life expectancy at birth, women (dataset 2839) and men (2840),
# by region 2010-2025, updated 2026-11-12 (revised series after the 2026 census). Read 9 Dec 2026.
# region: (women 2010, women 2025, men 2010, men 2025)
LE = {
 "Uzbekistan": (74.7, 77.9, 71.0, 75.0), "Karakalpakstan": (73.2, 78.6, 70.6, 77.6), "Andijan": (73.6, 76.5, 70.5, 73.6),
 "Bukhara": (74.4, 78.5, 71.4, 76.0), "Jizzakh": (74.4, 77.2, 71.2, 73.3), "Kashkadarya": (74.8, 76.4, 72.8, 73.8),
 "Navoi": (74.9, 79.8, 71.6, 77.7), "Namangan": (74.5, 76.2, 71.0, 74.0), "Samarkand": (73.5, 76.3, 70.4, 73.2),
 "Surkhandarya": (73.2, 75.8, 73.2, 73.8), "Syrdarya": (73.7, 76.6, 69.9, 73.9), "Tashkent region": (74.7, 80.1, 69.3, 75.9),
 "Fergana": (74.6, 78.4, 71.0, 75.8), "Khorezm": (74.1, 77.5, 70.9, 74.5), "Tashkent city": (77.6, 81.4, 70.7, 78.4)}
assert LE["Uzbekistan"][1] == 77.9 and LE["Uzbekistan"][3] == 75.0   # matches the press release of 13 Nov 2026 (women 77.9, men 75.0)
# Kyrgyzstan for comparison (economist.kg, 30 Nov 2026, citing the National Statistical Committee): women 76.9, men 68.7, gap 8.2 (2025)
