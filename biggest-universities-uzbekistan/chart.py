import os, sys
import csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "circle"))
from lib8 import *

rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "university_students_june_2026.csv"))))[:10]
items = [(r["university_en"], int(r["students"]), r["ownership"]) for r in rows]
assert sum(1 for *_, o in items if o == "private") == 6
assert items[0][1] == 68874 and items[-1][1] == 26717

fig, ytop = poster("Six of the ten biggest\nuniversities in Uzbekistan\nare private",
                   "Students at the ten largest universities, June 2026.\n"
                   "Blue: private.  Grey: state.",
                   "HIGHER EDUCATION IN UZBEKISTAN   ·   STUDENTS PER UNIVERSITY")
cols = [BLUE if o == "private" else GREY for *_, o in items]
hbars(fig, [0.06, 0.12, 0.80, ytop - 0.03 - 0.12], [(n, v) for n, v, _ in items],
      lambda v: f"{v:,}", cols, label_size=12, value_size=12)
footer(fig, "Source: National Agency for Quality Assurance in Education, national rating of higher education institutions,\n"
       "analysis of the student-teacher ratio (nqaae.uz), data as of June 2026. Counts are as listed in the report;\n"
       "for some universities they include campuses in other cities.")
fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "image.png"), facecolor=BG)
print("ok")
