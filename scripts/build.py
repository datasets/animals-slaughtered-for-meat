"""Build data/*.csv from archive/ (FAOSTAT "Crops and livestock products" and world population).
    python3 scripts/build.py        (standard library only)

countries.csv  animals slaughtered for meat, one row per country, species and year
world.csv      FAO's world totals by species and year, the total for all of them, and animals per person
regions.csv    FAO's totals for continents, subregions and country groups

FAO gives poultry, rabbits and rodents in thousands; here every figure is a plain number of animals. The fat,
offal and hide items in FAO's file count the same animals again, so only the meat items are used.

scripts/areas.csv says which kind each FAO area is, so a new or renamed area stops the build until someone
classes it. The build also stops if columns, items or units change, a key repeats, the world series has a gap or misses a
year other areas have, a world total jumps implausibly, the country list shrinks, or the countries don't add up
to FAO's world total.
"""
import csv, gzip, json, pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
ITEMS = json.loads((ROOT / "scripts" / "species.json").read_text(encoding="utf-8"))
ORDER = [s["species"] for s in ITEMS.values()]
HEADER = ["Area Code", "Area Code (M49)", "Area", "Item Code", "Item Code (CPC)", "Item", "Element Code", "Element",
          "Year Code", "Year", "Unit", "Value", "Flag", "Note"]
STATUS = {"A": "official", "E": "estimated", "I": "imputed", "X": "external", "M": "missing"}
WORLD = 5000
MIN_LAST, MIN_COUNTRIES = 2024, 190
FIRST_TOTAL = 8.36e9  # all animals in 1961; far from this means the units changed
TOLERANCE = 0.08  # FAO's world totals allow for some countries whose own figure it doesn't publish


def stop(msg):
    raise SystemExit(f"build: {msg}")


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


with open(ROOT / "scripts" / "areas.csv", newline="", encoding="utf-8") as f:
    areas = {int(r["fao_code"]): r for r in csv.DictReader(f)}
kind = {a: r["kind"] for a, r in areas.items()}
series = defaultdict(dict)  # (area, species) -> year -> (animals, status)
with gzip.open(ROOT / "archive" / "faostat-slaughtered.csv.gz", "rt", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    if next(reader) != HEADER:
        stop("columns changed")
    for row in reader:
        r = dict(zip(HEADER, row))
        s = ITEMS.get(r["Item Code"])
        if not s or (s["item"], s["element"], s["unit"]) != (r["Item"], r["Element Code"], r["Unit"]) or r["Element"] != "Producing Animals/Slaughtered":
            stop(f"item, element or unit changed: {r}")
        a, y = int(r["Area Code"]), int(r["Year"])
        if a not in areas or areas[a]["name"] != r["Area"]:
            stop(f"area not in scripts/areas.csv or renamed: {a} {r['Area']}")
        if r["Flag"] not in STATUS or (r["Value"] == "") != (r["Flag"] == "M"):
            stop(f"unknown flag, or a value and flag that disagree: {r}")
        status = "unofficial" if r["Flag"] == "X" and r["Note"] == "Unofficial figure" else STATUS[r["Flag"]]
        n = None
        if r["Value"]:
            n = round(float(r["Value"]) * (1000 if s["unit"] == "1000 An" else 1))
            if n < 0:
                stop(f"negative value: {r}")
        if y in series[a, s["species"]]:
            stop(f"repeated key {r['Area']} {s['species']} {y}")
        series[a, s["species"]][y] = (n, status)

world = {sp: {y: n for y, (n, _) in series[WORLD, sp].items() if n is not None} for sp in ORDER}
last = max(world["Chickens"])
years = list(range(1961, last + 1))
if last < MIN_LAST:
    stop(f"history shrank: last year {last}")
seen = {y for v in series.values() for y in v}
if (min(seen), max(seen)) != (years[0], last):
    stop(f"the world covers {years[0]}-{last} but the file covers {min(seen)}-{max(seen)}")
for sp in ORDER:
    if sorted(world[sp]) != years:
        stop(f"the world series for {sp} has gaps")
    for y in years:
        parts = sum(v[y][0] or 0 for (a, s), v in series.items() if s == sp and kind[a] in ("country", "former") and y in v)
        if abs(parts / world[sp][y] - 1) > TOLERANCE:
            stop(f"{sp} {y}: countries add to {parts}, world is {world[sp][y]}")

# A change of units would show as a jump. Small species move more: donkeys rose 4.4 times in 1992.
total = {y: sum(world[sp][y] for sp in ORDER) for y in years}
for name, s, most in [("all animals", total, 1.15), *((sp, world[sp], 1.5 if max(world[sp].values()) > 1e7 else 5) for sp in ORDER)]:
    for y in years[1:]:
        if not 1 / most < s[y] / s[y - 1] < most:
            stop(f"implausible jump in the world total for {name}: {s[y - 1]} in {y - 1}, {s[y]} in {y}")
if not 0.8 < total[1961] / FIRST_TOTAL < 1.2:
    stop(f"implausible world total for 1961: {total[1961]}")

# Leave out animals a place has never slaughtered, but keep a zero or a blank once it has a figure.
used = [k for k, v in series.items() if any(n for n, _ in v.values())]
places = {a for a, _ in used if kind[a] == "country"}
if len(places) < MIN_COUNTRIES:
    stop(f"only {len(places)} countries")


def rows(kinds):
    for a, sp in sorted((k for k in used if kind[k[0]] in kinds), key=lambda k: (areas[k[0]]["name"], ORDER.index(k[1]))):
        for y in sorted(series[a, sp]):
            if kind[a] in ("country", "former") and series[a, sp][y][1] == "external":
                stop(f"{areas[a]['name']} {sp} {y}: status external is new; add it to datapackage.json")
            yield a, sp, y, *series[a, sp][y]


blank = lambda n: "" if n is None else n
write("countries.csv", ["country", "iso3", "type", "species", "year", "animals", "status"],
      [[areas[a]["name"], areas[a]["iso3"], "country" if kind[a] == "country" else "former state", sp, y, blank(n), st]
       for a, sp, y, n, st in rows(("country", "former"))])

people = {}
with open(ROOT / "archive" / "world-population.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if (r["Area"], r["Element"], r["Unit"]) != ("World", "Total Population - Both sexes", "1000 No") or int(r["Year"]) in people:
            stop(f"population extract changed: {r}")
        people[int(r["Year"])] = round(float(r["Value"]) * 1000)
if not set(years) <= set(people):
    stop("world population is missing for some years")
write("world.csv", ["species", "year", "animals", "share_of_animals_percent", "people", "animals_per_person"],
      [[sp, y, s[y], f"{100 * s[y] / total[y]:.3f}", people[y], f"{s[y] / people[y]:.5f}"]
       for sp, s in [("All land animals", total), *world.items()] for y in years])
write("regions.csv", ["region", "region_type", "species", "year", "animals"],
      [["China, total" if areas[a]["name"] == "China" else areas[a]["name"], kind[a], sp, y, blank(n)]
       for k in ("continent", "subregion", "country group", "combined area") for a, sp, y, n, _ in rows((k,))])
print(f"1961-{last}, {len(places)} countries and territories, {total[last]:,} animals in {last}")
