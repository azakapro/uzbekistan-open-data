# What one square metre costs in each Tashkent district

Posted on LinkedIn on 8 December 2026.  
**Data:** official average apartment prices per m² for Tashkent's 12 districts (1 September 2026); district borders from OpenStreetMap  
**Tools:** Python (matplotlib)

![Price per square metre by district](image.png)

## What the data shows

One square metre of an apartment in Tashkent costs from **11.0 to 25.3 million soums**, depending on the district.

- Most expensive: **Shaykhantahur, 25.3 million soums per m²**. A 50 m² flat there costs 8.6 years of the average Tashkent salary.
- Cheapest: **Yangihayot, 11.0 million**. The same flat costs 3.7 years.
- The centre (Shaykhantahur, Mirabad, Yakkasaray, Mirzo Ulugbek) is above 19 million. The south (Sergeli, Bektemir, Yangihayot) is at 11.0 to 11.5 million.

| District | Million soums per m² | Years of salary for 50 m² |
|---|---:|---:|
| Shaykhantahur | 25.3 | 8.6 |
| Mirabad | 23.2 | 7.9 |
| Yakkasaray | 20.5 | 6.9 |
| Mirzo Ulugbek | 19.6 | 6.6 |
| Yunusabad | 17.0 | 5.8 |
| Chilanzar | 16.7 | 5.7 |
| Almazar | 14.2 | 4.8 |
| Yashnabad | 14.2 | 4.8 |
| Uchtepa | 13.7 | 4.6 |
| Bektemir | 11.5 | 3.9 |
| Sergeli | 11.5 | 3.9 |
| Yangihayot | 11.0 | 3.7 |

## Method

- **Prices:** National Centre for Mass Valuation of Real Estate (Cadastre Agency). These are average asking prices of apartments on listing platforms as of 1 September 2026 (published 16–20 September 2026). They cover all apartments, not only new builds.
- **Salary:** the average monthly wage in Tashkent city for January–September 2026 was 12.3 million soums before tax (National Statistics Committee). Years = price of a 50 m² flat ÷ (12 × monthly salary), spending nothing else.
- **Borders:** OpenStreetMap district boundaries (admin_level 6), simplified to 4 decimal places.

## Files

| File | Contents |
|---|---|
| `image.png` | The image as posted |
| `price_per_m2_by_district.csv` | Price per m² and years of salary for a 50 m² flat, by district |
| `tashkent_districts_price_per_m2.geojson` | The 12 district polygons with the same numbers |

## Licence of the data

District borders © OpenStreetMap contributors, available under the [ODbL](https://www.openstreetmap.org/copyright). If you reuse the GeoJSON, keep this credit. The prices are official published figures.

Author: Azizullo Temirov · [linkedin.com/in/azizullo](https://www.linkedin.com/in/azizullo)

Data and images: CC BY 4.0. Please credit the original source named above and link to this repository.
