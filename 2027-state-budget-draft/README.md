# Draft State Budget of Uzbekistan for 2027

Five charts made from the draft law "On the State Budget of the Republic of Uzbekistan for 2027".

**Source:** Ministry of Economy and Finance of Uzbekistan. The draft law, the Budget Message (Budjetnoma) and the "Budget for Citizens" were published on openbudget.uz on 9 December 2026:

- News page: https://new.openbudget.uz/uz/about/news/ozbekiston-respublikasining-2027-yil-ucun-ozbekiston-respublikasining-davlat-budjeti-togrisida-gi-qonuni-loyihasi-va-budjetnoma-islab-ciqildi-384
- Draft law (PDF, 61 pages, Uzbek Cyrillic): https://api-portal.gov.uz/uploads/3/2026/12/09/e283b5ab-51f8-0e62-22ab-7deca1557fec_media_.pdf

The Legislative Chamber adopted the draft in its first reading on 9 December 2026. Figures can change before the final law is signed.

## Files

| Chart | Data | What it shows | PDF pages |
|---|---|---|---|
| `images/B1_Debt_Repayments_2027_2029.png` | `data/debt_repayment.csv` | Planned repayment of state debt: 43.9 trillion soums in 2027, 69.1 in 2028, 94.7 in 2029 (annex 1, line X). Interest is separate: 27.1 trillion in 2027 (annex 5). | 14, 43 |
| `images/B2_AI_and_Startups_2027.png` | `data/ai_and_startup_lines.csv` | Budget lines named for AI (1,141 billion soums) or startups (487 billion). | 19, 29, 43, 45 |
| `images/B3_Sin_Taxes_for_Health_2027.png` | `data/ncd_fund_spending.csv` | The Fund for Fighting Non-communicable Diseases gets 4,688 billion soums from excise on sweetened drinks, chips, tobacco, alcohol, beer and energy drinks. All 12 lines; the chart groups them into 6. | 27–28 |
| `images/B4_Regions_Pay_Their_Way_2027.png` | `data/regional_budgets.csv` | Own revenue as a share of spending for Karakalpakstan, the 12 regions and Tashkent city. The gap equals the regulating transfer from the republic budget (annex 7). | 57–58 |
| `images/B5_Where_Revenue_Comes_From_2027.png` | `data/republic_budget_revenue.csv` | Revenue forecast of the republic budget, 329.9 trillion soums, by source. | 30 |

## Notes

- Amounts are in billion soums. The PDF gives annexes 3 and 5 in million soums; they were divided by 1,000.
- Annex 6 revenue excludes the tobacco excise shares; spending includes local debt service, budget loans to be returned and transfers to the State Medical Insurance Fund (footnotes of annex 6).
- The republic budget is only part of the State Budget: most personal income tax goes to local budgets (article 12), so it looks small in chart 5.
- Every number was checked against the PDF text; the scripts in `code/` assert the totals (for example, the 12 lines of the fund add up to 4,688.2375 billion, and the 14 regional transfers to 28,166.5 billion).

## Code

`code/data.py` holds the figures with the text as printed in the PDF and the page. `code/b1_debt.py` … `b5_revenue.py` draw the charts with matplotlib and the Inter font (`python3 b1_debt.py` writes to `out/`).

Data and images: CC BY 4.0. Code: MIT. Author: Azizullo Temirov · linkedin.com/in/azizullo
