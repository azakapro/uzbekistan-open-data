# Tashkent's metro has 50 stations and 71 km of lines.

Post on LinkedIn, 12 Dec 2026.

## What the data shows

- I drew an 800-metre circle around every station, about a 10-minute walk, and measured how much of each district falls inside.
- By 2030 the plan is 79 stations and 103 km.
- Only 18% of the city's territory is within 800 m of a station.
- Best covered: Mirobod (34%) and Chilonzor (33%).
- Yunusobod and Shayxontohur: 28% and 27%.
- Bektemir 8%, Olmazor and Yakkasaroy 10% each.
- Uchtepa: 0%. The district has no metro station.

## Method and limits

- How I counted: straight-line distance from station points on OpenStreetMap, district borders from the same map. This is a share of territory, not of residents, and real walking routes are longer than straight lines.

## Files

| File | Contents |
|---|---|
| `image.png` | The image as posted |
| `metro_stations.csv` | Table from the post |
| `district_share_within_800m.csv` | Table from the post |
| `district_area.csv` | Table from the post |
| `data.json` | Every figure used in the chart, by name of the variable in the code |
| `chart.py` | The code that draws the image (uses `tools/poster.py`) |

## The post

```
Tashkent's metro has 50 stations and 71 km of lines.

I drew an 800-metre circle around every station, about a 10-minute walk, and measured how much of each district falls inside.

→ Only 18% of the city's territory is within 800 m of a station.
→ Best covered: Mirobod (34%) and Chilonzor (33%).
→ Yunusobod and Shayxontohur: 28% and 27%.
→ Bektemir 8%, Olmazor and Yakkasaroy 10% each.
→ Uchtepa: 0%. The district has no metro station.

By 2030 the plan is 79 stations and 103 km.

How I counted: straight-line distance from station points on OpenStreetMap, district borders from the same map. This is a share of territory, not of residents, and real walking routes are longer than straight lines.
```

Author: Azizullo Temirov · [linkedin.com/in/azizullo](https://www.linkedin.com/in/azizullo)

Data and images: CC BY 4.0. Please credit the original source named above and link to this repository.
