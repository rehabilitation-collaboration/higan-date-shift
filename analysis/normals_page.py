"""Download the daily normals (1991-2020, mean temperature) published by the Japan Meteorological Agency, for a check only."""
import csv, re, time, urllib.request
from pathlib import Path

URL = "https://www.data.jma.go.jp/stats/etrn/view/nml_sfc_d.php?prec_no={}&block_no={}&year=&month={}&day=&view="
STATIONS = {"abashiri": (17, 47409, "網走"), "nemuro": (18, 47420, "根室"), "suttsu": (16, 47421, "寿都"),
            "yamagata": (35, 47588, "山形"), "ishinomaki": (34, 47592, "石巻"), "fushiki": (55, 47606, "伏木"),
            "choshi": (45, 47648, "銚子"), "sakai": (69, 47742, "境"), "hamada": (68, 47755, "浜田"),
            "hikone": (60, 47761, "彦根"), "tadotsu": (72, 47890, "多度津"), "naze": (88, 47909, "名瀬"),
            "ishigaki": (91, 47918, "石垣島")}


def main():
    rows = [("station", "month", "day", "tavg")]
    for key, (prec, block, name) in STATIONS.items():
        for month in range(1, 13):
            req = urllib.request.Request(URL.format(prec, block, month), headers={"User-Agent": "Mozilla/5.0 (research)"})
            html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
            heads = [re.sub(r"<[^>]+>", "", h) for h in re.findall(r"<th[^>]*>(.*?)</th>", html, re.S)]
            col = next(i for i, h in enumerate(heads) if h.startswith("平均気温")) - next(i for i, h in enumerate(heads) if h.startswith("降水量")) + 1
            if name not in html:
                raise SystemExit(f"STOP {key} {month}")
            for tr in re.findall(r'<tr[^>]*class="mtx"[^>]*>(.*?)</tr>', html, re.S):
                td = [re.sub(r"<[^>]+>|&nbsp;", "", x).strip() for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
                m = re.fullmatch(r"(\d+)日?", td[0]) if td else None
                if m and len(td) > col and re.fullmatch(r"-?\d+\.\d", td[col]):
                    rows.append((key, month, int(m.group(1)), td[col]))
            time.sleep(1)
    out = Path(__file__).resolve().parent.parent / "data/normals.csv"
    with open(out, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    print(len(rows) - 1, "days")


if __name__ == "__main__":
    main()
