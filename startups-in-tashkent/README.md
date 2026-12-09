# Startups in Tashkent: where they work

Posted on LinkedIn on 4 December 2026 as a map.  
**Data:** 117 Tashkent startups whose address could be found (3 December 2026)  
**Tools:** Python, OpenStreetMap streets and district borders

## What the map shows

This isn't every startup in the city, only the ones whose address could be found.

- **117 startups across 12 districts.** 25 of them work on AI (21%).
- Shaykhantahur and Yunusabad lead with 22 each, then Mirzo Ulugbek with 20. These three districts hold 55% of the startups (64 of 117).
- Two buildings host five startups each, one in Yakkasaray and one in Yunusabad.
- The south of the city (Sergeli, Bektemir, Yangihayot) has only 3 startups between them.

| District | Startups |
|---|---:|
| Shaykhantahur | 22 |
| Yunusabad | 22 |
| Mirzo Ulugbek | 20 |
| Mirabad | 14 |
| Yakkasaray | 12 |
| Yashnabad | 10 |
| Almazar | 6 |
| Chilanzar | 6 |
| Uchtepa | 2 |
| Bektemir | 1 |
| Sergeli | 1 |
| Yangihayot | 1 |

## Method

1. **Names:** Tashkent startups past the idea stage on [Startup Base](https://startupbase.uz) (IT Park), plus well-known Tashkent tech companies.
2. **Addresses:** the office address where the company publishes one (website, LinkedIn, map listing). That gives 16 startups. For the other 101 the address is the legal (registration) address from the company register ([orginfo.uz](https://orginfo.uz)). A legal address can be a home or an IT Park address rather than where the team works, so read it as "registered in this district".
3. **Districts:** each point was assigned to a district by point-in-polygon with the OpenStreetMap district borders (admin_level 6).

## Files

- `startups_tashkent_dec2026.csv`: the 117 startups with sector, district, address type and source. The street address is given only for the 16 startups that publish their office address themselves.

What is left out, and why:
- **Registered (legal) addresses:** a small company is often registered at a founder's home, so these 101 street addresses are not published here. Only the district is given.
- **Coordinates:** they came from commercial map geocoders (Yandex Maps, 2GIS), whose terms do not allow redistribution.

The map image is in the LinkedIn post. Corrections are welcome: open an issue.

Author: Azizullo Temirov · [linkedin.com/in/azizullo](https://www.linkedin.com/in/azizullo)

Data and images: CC BY 4.0. Please credit the original source named above and link to this repository.
