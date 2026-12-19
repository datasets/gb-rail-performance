"""Build Great Britain passenger rail punctuality and cancellations by operator from the ORR data portal.

ORR tables (CSV download by contentId, no key):
  3138 train punctuality at recorded station stops by operator, periodic (contentId 1681)
  3124 trains planned and cancellations by operator, periodic (contentId 1683)
Writes data/punctuality.csv and data/cancellations.csv, one row per operator and four-week rail period.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://dataportal.orr.gov.uk/umbraco/api/databricksreport/downloadcsv?contentId={}"
PUNCT = {"Recorded Station Stops": "station_stops", "Early": "early_pct", "On Time Within 59 Seconds": "on_time_pct",
         "Time To 3": "within_3_min_pct", "Time To 5": "within_5_min_pct", "Time To 10": "within_10_min_pct",
         "Time To 15": "within_15_min_pct", "Time To 20": "within_20_min_pct", "Time To 30": "within_30_min_pct",
         "Minutes 15 Plus": "late_15_min_plus_pct", "Minutes 20 Plus": "late_20_min_plus_pct", "Minutes 30 Plus": "late_30_min_plus_pct",
         "On Time Within 59 Seconds Maa": "on_time_pct_annual_average", "Time To 3 Maa": "within_3_min_pct_annual_average"}
CANC = {"Number Of Trains Planned": "trains_planned", "Number Of Trains Part Cancelled": "trains_part_cancelled",
        "Number Of Trains Full Cancelled": "trains_fully_cancelled", "Cancellation Number": "cancellations_score",
        "Cancellations Score By Responsibility Infrastructure And Network Management": "score_network_rail",
        "Cancellations Score By Responsibility Infrastructure Owner External Event": "score_network_rail_external",
        "Cancellations Score By Responsibility Train Operator Fault": "score_operator",
        "Cancellations Score By Responsibility Operator External Event": "score_operator_external",
        "Periodic Cancellations Percentage": "cancellations_pct",
        "Moving Annual Average Cancellations Percentage": "cancellations_pct_annual_average"}


def fetch(content_id):
    req = urllib.request.Request(URL.format(content_id), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode("utf-8-sig"))))


def period(tp):
    m = re.fullmatch(r"Apr (\d{4}) to Mar (\d{4}) \(Period (\d{2})\)", tp.strip())
    assert m and int(m.group(2)) == int(m.group(1)) + 1, tp
    return f"{m.group(1)}-{m.group(2)[2:]}", int(m.group(3))


def val(v):
    v = v.strip()
    return "" if v.startswith("[") or v == "" else v


def write(name, raw, opcol, cols, minrows):
    if len(raw) < minrows or not set(cols) <= set(raw[0]):
        sys.exit(f"{name}: unexpected response ({len(raw)} rows)")
    out = []
    for r in raw:
        fy, p = period(r["Time Period"])
        out.append([fy, p, r[opcol].strip()] + [val(r[c]) for c in cols])
    out.sort(key=lambda x: (x[0], x[1], x[2] != "Great Britain", x[2]))
    keys = {(x[0], x[1], x[2]) for x in out}
    assert len(keys) == len(out), f"{name}: duplicate rows"
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["financial_year", "period", "operator"] + list(cols.values()))
        w.writerows(out)
    return out


def main():
    p = write("punctuality.csv", fetch(1681), "Operator", PUNCT, 3500)
    c = write("cancellations.csv", fetch(1683), "National Or Operator", CANC, 2000)
    print(f"punctuality {len(p)} rows to {p[-1][0]} P{p[-1][1]}; cancellations {len(c)} rows to {c[-1][0]} P{c[-1][1]}")


if __name__ == "__main__":
    main()
