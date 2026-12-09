# Coworking spaces in Uzbekistan

Posted on LinkedIn as two maps: Tashkent on 3 December 2026 and all of Uzbekistan on 5 December 2026. Data as of 4 December 2026.

## What the data shows

- 47 private coworking locations in Uzbekistan; 37 of them (79%) are in Tashkent city, home to 8% of the population.
- Tashkent city has 11.3 per million people; the rest of the country 0.3.
- Seven regions have no private coworking: Kashkadarya, Andijan, Namangan, Surkhandarya, Bukhara, Jizzakh and Syrdarya.
- 16 public zones: an IT Park branch in every region plus 2 youth centres.

**Correction:** the Tashkent post of 3 December counted 35 locations from 19 operators. The correct figure is 37 from 20: Yandex Maps had wrongly marked both BB Works spaces as closed. The national post of 5 December carried the correction.

## Sources

- Yandex Maps (coworking category and searches in all 14 regions, in Uzbek, Russian and English), Google Maps (30+ cities and towns), 2GIS (Tashkent and Samarkand), Yellow Pages Uzbekistan, checked 2–4 December 2026
- Operator sites: [cspace.uz](https://cspace.uz/), [bbworks.uz](https://bbworks.uz/), [IT Park branches](https://it-park.uz/en/itpark/infrastructure)
- [Spot.uz, coworkings of Tashkent, 8 October 2026](https://www.spot.uz/ru/2026/10/08/coworking/)
- Population by region on 1 October 2026: National Statistics Committee

## Method

1. Listings from the map services above, merged and de-duplicated.
2. Kept places whose main business is shared or flexible workspace and that at least one source shows as open; checked operator sites where they exist. Where sources disagree on open/closed status, a place is kept only if two sources show it open.
3. IT Park branches and youth centres are counted separately as public coworking zones (free or subsidised, state-run).
4. Cafés, shops, schools, farms and unconfirmed places were removed; they are listed in `excluded.csv` with the reason.

## Files

| File | Contents |
|---|---|
| `coworking_locations.csv` | 63 locations: 47 private coworking spaces and 16 public zones, with operator, branch, address and source |
| `coworking_by_region.csv` | Population, coworking count and coworking per million people for each region |
| `excluded.csv` | Places found on maps but not counted, with the reason |

Coordinates are not included: they came from commercial map services whose terms do not allow redistribution. The map images are in the LinkedIn posts.

Small or new spaces that are on no map can be missing. Corrections are welcome: open an issue.

Author: Azizullo Temirov · [linkedin.com/in/azizullo](https://www.linkedin.com/in/azizullo)

Data and images: CC BY 4.0. Please credit the original source named above and link to this repository.
