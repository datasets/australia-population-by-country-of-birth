"""Build Australia's population by country of birth from the Australian Bureau of Statistics (ABS).

data/population-by-country-of-birth.csv: one row per birthplace and year since 1996, from the ABS Data API
  (dataflow ERP_COB: all ages, men, women and both, Australia as a whole). The "Total" row is left out.
data/born-overseas.csv: people born in Australia and overseas every year since 1891, from the table on the ABS
  release page, with exact counts from the API for 1996 on.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://data.api.abs.gov.au/rest/data/ABS,ERP_COB/TOT.1+2+3..AUS.A?format=csvfilewithlabels&startPeriod=1996"
PAGE = "https://www.abs.gov.au/statistics/people/population/australias-population-country-birth/latest-release"
CAPTION = "Proportion of Australia&#039;s population born overseas"
HEADERS = ["Year", "Proportion of overseas-born (%)", "Number of Australian-born (M)", "Number of overseas-born (M)"]
SEX = {"3": "population", "1": "males", "2": "females"}
# First digit of the ABS country code: major groups of the Standard Australian Classification of Countries, 2016
REGIONS = {"1": "Oceania and Antarctica", "2": "North-West Europe", "3": "Southern and Eastern Europe",
           "4": "North Africa and the Middle East", "5": "South-East Asia", "6": "North-East Asia",
           "7": "Southern and Central Asia", "8": "Americas", "9": "Sub-Saharan Africa"}
AUSTRALIA, NORFOLK, NORFOLK_FROM = "1101", "1102", 2016  # ABS counts Norfolk Island as Australian-born from 2016
MAX_ROUNDING_GAP = 600  # about 250 birthplaces, each rounded to the nearest 10


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
    return urllib.request.urlopen(req, timeout=180).read().decode("utf-8-sig")


def countries():
    values, names = {}, {}
    for r in csv.DictReader(io.StringIO(fetch(API))):
        assert (r["AGE"], r["REGION"], r["FREQ"], r["UNIT_MEASURE"]) == ("TOT", "AUS", "A", "PSNS"), r
        code, year = r["COUNTRY_BIRTH"], int(r["TIME_PERIOD"])
        key = (code, year, SEX[r["SEX"]])
        assert key not in values, f"repeated {key}"
        values[key] = int(r["OBS_VALUE"])
        assert values[key] >= 0, key
        names[code] = r["Country of Birth"].strip()
    years = sorted({k[1] for k in values})
    assert years[0] == 1996 and years == list(range(1996, years[-1] + 1)) and len(years) >= 30, years
    assert names.pop("TOT") == "Total" and names[AUSTRALIA] == "Australia" and names[NORFOLK] == "Norfolk Island"
    # Every other code must be a single birthplace (four digits, not a group), so the rows can be added up
    assert all(re.fullmatch(r"[1-9]\d{3}", c) and not c.endswith("00") for c in names), sorted(names)
    assert len(names) >= 250 and len(values) == (len(names) + 1) * len(years) * 3
    for y in years:
        for col in SEX.values():
            gap = sum(values[c, y, col] for c in names) - values["TOT", y, col]
            assert abs(gap) <= MAX_ROUNDING_GAP, f"{y} {col}: birthplaces miss the total by {gap}"
        for c in [*names, "TOT"]:
            assert abs(values[c, y, "males"] + values[c, y, "females"] - values[c, y, "population"]) <= 20, (c, y)
    rows = [{"year": y, "country_code": c, "country": names[c], "region": REGIONS[c[0]],
             **{col: values[c, y, col] for col in SEX.values()}} for c in sorted(names) for y in years]
    return rows, values, years


def born_overseas(values, years):
    page = fetch(PAGE)
    tables = [t for t in re.findall(r"<table.*?</table>", page, re.S) if CAPTION in t]
    assert len(tables) == 1, f"{len(tables)} tables titled '{CAPTION}'"
    cells = [re.findall(r"<t[hd][^>]*>\s*(.*?)\s*</t[hd]>", tr, re.S) for tr in re.findall(r"<tr.*?</tr>", tables[0], re.S)]
    assert cells[0] == HEADERS, cells[0]
    table = {int(r[0]): [float(x) for x in r[1:]] for r in cells[1:]}
    assert list(table) == list(range(1891, max(table) + 1)), "years missing from the 1891 series"
    assert max(table) == years[-1], f"release page ends in {max(table)}, API in {years[-1]}: try again when both are updated"
    rows = []
    for y, (percent, aus_m, overseas_m) in table.items():
        row = {"year": y, "basis": "Census" if y < 1992 else "Estimated resident population", "total_population": "",
               "born_in_australia": round(aus_m * 1e6), "born_overseas": round(overseas_m * 1e6),
               "born_overseas_percent": percent}
        if y in years:
            total = values["TOT", y, "population"]
            aus = values[AUSTRALIA, y, "population"] + (values[NORFOLK, y, "population"] if y >= NORFOLK_FROM else 0)
            assert abs(aus - row["born_in_australia"]) <= 5100 and abs(total - aus - row["born_overseas"]) <= 5100, y
            assert abs((total - aus) / total * 100 - percent) <= 0.06, y
            row.update(total_population=total, born_in_australia=aus, born_overseas=total - aus)
        rows.append(row)
    return rows


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")


def main():
    rows, values, years = countries()
    overseas = born_overseas(values, years)
    (ROOT / "data").mkdir(exist_ok=True)
    write("population-by-country-of-birth.csv", rows)
    write("born-overseas.csv", overseas)


if __name__ == "__main__":
    main()
