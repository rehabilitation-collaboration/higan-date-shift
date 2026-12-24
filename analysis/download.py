"""Download daily mean temperature for the 13 stations from the JMA past weather pages.

One CSV per station and year (date, cell text as shown by JMA). Existing files are skipped, so the script can be restarted.
It prints counts only, never temperatures.
"""
import csv, re, sys, time, urllib.request
from calendar import monthrange
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / "data/raw"
URL = "https://www.data.jma.go.jp/stats/etrn/view/daily_s1.php?prec_no={}&block_no={}&year={}&month={}&day=&view="
STATIONS = {  # key: (prefecture number, station number, name on the page)
    "abashiri": (17, 47409, "網走"), "nemuro": (18, 47420, "根室"), "suttsu": (16, 47421, "寿都"),
    "yamagata": (35, 47588, "山形"), "ishinomaki": (34, 47592, "石巻"), "fushiki": (55, 47606, "伏木"),
    "choshi": (45, 47648, "銚子"), "sakai": (69, 47742, "境"),
    "hamada": (68, 47755, "浜田"), "hikone": (60, 47761, "彦根"),
    "tadotsu": (72, 47890, "多度津"), "naze": (88, 47909, "名瀬"), "ishigaki": (91, 47918, "石垣島"),
}
YEARS = [*range(1901, 1931), *range(1991, 2021)]
DELAY = 1.0
TAVG = 6          # column of the daily mean temperature


def parse(html, name, year, month):
    """Rows (date, cell text). Stops if the page is not the expected station, month and layout."""
    if not re.search(rf"{name}（[^<]*{year}年{month}月（日ごとの値）", html):
        raise ValueError("unexpected page title")
    if not re.search(r"気温\(℃\)", html):
        raise ValueError("no temperature heading")
    rows = []
    for tr in re.findall(r'<tr[^>]*class="mtx"[^>]*>(.*?)</tr>', html, re.S):
        td = [re.sub(r"<[^>]+>|&nbsp;", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(td) > TAVG and td[0].isdigit():
            rows.append((f"{year}-{month:02d}-{int(td[0]):02d}", td[TAVG]))
    if len(rows) != monthrange(year, month)[1]:
        raise ValueError(f"{len(rows)} rows")
    return rows


def fetch(url):
    for wait in (10, 60, 300, None):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research)"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8")
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    for key, (prec, block, name) in STATIONS.items():
        for year in YEARS:
            out = RAW / f"{key}_{year}.csv"
            if out.exists():
                continue
            rows = []
            for month in range(1, 13):
                try:
                    rows += parse(fetch(URL.format(prec, block, year, month)), name, year, month)
                except ValueError as e:
                    sys.exit(f"STOP {key} {year}-{month}: {e}")
                time.sleep(DELAY)
            tmp = out.with_suffix(".tmp")
            with open(tmp, "w", newline="") as f:
                csv.writer(f).writerows([("date", "tavg"), *rows])
            tmp.rename(out)
        print(key, "done", flush=True)


if __name__ == "__main__":
    main()
