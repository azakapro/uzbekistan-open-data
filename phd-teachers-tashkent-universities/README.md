# One teacher with a PhD for every 20 students at New Uzbekistan University. At MDIS, one for every 641.

Post on LinkedIn, 24 Jan 2027.

## What the data shows

- Teachers with a PhD or DSc per 1,000 students: New Uzbekistan University 50.3, Medical University 39.9, National University 20.0.
- At the bottom: Inha 8.8, Westminster 7.7, Bucheon 6.9, Kimyo 5.2, MDIS 1.6.
- Two Russian branches are near the top: Gubkin 43.1, Plekhanov 36.2.
- More teachers does not mean more PhDs. Bucheon has 54 teachers per 1,000 students, more than the National University's 38, but only 7 of them hold a PhD.

## Sources

- National Agency for Quality Assurance in Education (NQAAE), profiles of higher education institutions: [nqaae.uz/uz/higher](https://nqaae.uz/uz/higher/). All 213 profiles read on 17 December 2026; the 98 in Tashkent city are in the CSV. Students as of 26 June 2026, teaching staff as of 1 May 2026.

## Method and limits

- Students = bachelor's plus master's students on the profile. Teachers = all professors and teachers on the profile. Teachers with a PhD or DSc = the profile's "scientific potential" count (teachers_scientific_degree_count).
- The national count of scientific potential also includes professor and docent titles, so a few teachers in the count may have a title without a degree.
- Foreign degrees that have not been recognised in Uzbekistan may be missing from the count; this would lower the figures of foreign branches more than others.
- The chart shows 18 of the 98 universities, chosen as well-known names of every type (state, private, foreign branches). The full list is in the CSV.
- Kimyo International University's profile covers its Samarkand and Namangan branches too.

## Files

| File | Contents |
|---|---|
| `image.png` | The image as posted |
| `tashkent_universities_staff_2026.csv` | Data behind the chart |
| `data.json` | The figures drawn in the chart |
| `chart.py` | The code that draws the image (uses `tools/circle/lib8.py` and `simple.py`) |

## The post

```
One teacher with a PhD for every 20 students at New Uzbekistan University. At MDIS, one for every 641.

I compared 18 of Tashkent's 98 universities, using the national quality agency's university profiles.

→ Teachers with a PhD or DSc per 1,000 students: New Uzbekistan University 50.3, Medical University 39.9, National University 20.0.
→ At the bottom: Inha 8.8, Westminster 7.7, Bucheon 6.9, Kimyo 5.2, MDIS 1.6.
→ Two Russian branches are near the top: Gubkin 43.1, Plekhanov 36.2.
→ More teachers does not mean more PhDs. Bucheon has 54 teachers per 1,000 students, more than the National University's 38, but only 7 of them hold a PhD.

The count includes professor and docent titles. Foreign degrees not recognised in Uzbekistan may be missing.

Source: National Agency for Quality Assurance in Education (nqaae.uz), university profiles: students as of June 2026, teachers as of May 2026.
```

Author: Azizullo Temirov · [linkedin.com/in/azizullo](https://www.linkedin.com/in/azizullo)

Data and images: CC BY 4.0. Please credit the original source named above and link to this repository.
