"""Download FAO's slaughter figures and the UN's world population, and keep the rows this dataset uses.
    python3 scripts/fetch.py [crops-and-livestock.zip]        (standard library only)

FAO's crops and livestock file is about 34 MB zipped and 545 MB of CSV. It is read straight from the zip, and
only the rows counting animals slaughtered for meat are kept, unchanged, in archive/faostat-slaughtered.csv.gz.
archive/world-population.csv holds the world rows of FAO's population file (UN World Population Prospects).
archive/sources.json records each download's address, size, checksum and date. Give the path of a zip you
already have to skip the large download.
"""
import csv, datetime, gzip, hashlib, io, json, pathlib, shutil, sys, tempfile, time, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://bulks-faostat.fao.org/production/"
ITEMS = json.loads((ROOT / "scripts" / "species.json").read_text(encoding="utf-8"))


def download(url, path):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300) as r, open(path, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            return
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


def extract(zip_path, url, out, keep):
    """Copy the rows keep() accepts from the zip's data file to the open text file out; return a record of it."""
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith("(Normalized).csv")]
        if len(names) != 1:
            raise SystemExit(f"fetch: expected one data file in {url}, found {names}")
        info, n = z.getinfo(names[0]), 0
        reader = csv.reader(io.TextIOWrapper(z.open(names[0]), encoding="utf-8-sig", newline=""))
        head = next(reader)
        w = csv.writer(out, lineterminator="\n")
        w.writerow(head)
        test = keep(head)
        for row in reader:
            if test(row):
                w.writerow(row)
                n += 1
    if not n:
        raise SystemExit(f"fetch: no rows kept from {url}: codes changed")
    body = pathlib.Path(zip_path)
    return {"url": url, "zipBytes": body.stat().st_size, "zipSha256": hashlib.sha256(body.read_bytes()).hexdigest(),
            "fileDate": "%04d-%02d-%02d" % info.date_time[:3], "rowsKept": n}


def slaughtered(head):
    i, e = head.index("Item Code"), head.index("Element Code")
    want = {(code, s["element"]) for code, s in ITEMS.items()}
    return lambda row: (row[i], row[e]) in want


def world_people(head):
    a, e = head.index("Area Code"), head.index("Element Code")
    return lambda row: row[a] == "5000" and row[e] == "511"


files = []
with tempfile.TemporaryDirectory() as tmp:
    url = BASE + "Production_Crops_Livestock_E_All_Data_(Normalized).zip"
    big = sys.argv[1] if len(sys.argv) > 1 else tmp + "/qcl.zip"
    if len(sys.argv) < 2:
        download(url, big)
    # mtime=0 so the same rows always give the same file
    with open(ROOT / "archive" / "faostat-slaughtered.csv.gz", "wb") as raw, gzip.GzipFile("", "wb", 9, raw, mtime=0) as gz, \
            io.TextIOWrapper(gz, encoding="utf-8", newline="") as out:
        files.append({"name": "faostat-slaughtered.csv.gz", **extract(big, url, out, slaughtered)})
    url = BASE + "Population_E_All_Data_(Normalized).zip"
    download(url, tmp + "/population.zip")
    with open(ROOT / "archive" / "world-population.csv", "w", newline="", encoding="utf-8") as out:
        files.append({"name": "world-population.csv", **extract(tmp + "/population.zip", url, out, world_people)})
(ROOT / "archive" / "sources.json").write_text(json.dumps(
    {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}, indent=1) + "\n", encoding="utf-8")
for f in files:
    print(f"{f['name']}: kept {f['rowsKept']} rows from a file dated {f['fileDate']}")
