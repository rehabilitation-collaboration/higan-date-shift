"""template.md の {{鍵|形}} に結果を入れて manuscript.md と manuscript.pdf を作る。--check は保存した原稿と比べるだけ"""
import json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "results"
HOLE = re.compile(r"\{\{([A-Za-z0-9_.]+)\|([a-z0-9]+)\}\}")


FORMATS = {"n": lambda v: f"{v:,.0f}", "d": lambda v: f"{v:.1f}", "g": lambda v: f"{v:.3f}", "c": lambda v: f"{math.ceil(100 * v) / 100:.2f}", "f": lambda v: f"{math.floor(10 * v) / 10:.1f}", "t": str}
CSS = """@page{size:A4;margin:2.5cm;@bottom-center{content:counter(page);font-size:9pt}
@top-center{content:"This is a non-peer-reviewed preprint submitted to EarthArXiv.";font-size:9pt}}
body{font-family:"Times New Roman",Times,serif;font-size:11pt;line-height:1.5}
h1{font-size:16pt;text-align:center}h2{font-size:13.5pt;margin-top:1.4em}h3{font-size:11.5pt;margin-top:1.1em}
h2,h3{page-break-after:avoid}p{margin:0 0 .7em}ol li{overflow-wrap:anywhere;margin-bottom:.3em}
table{border-collapse:collapse;width:100%;font-size:7.5pt;line-height:1.3;margin:.4em 0 1.2em}
th,td{border-bottom:.5px solid #999;padding:3px 5px;text-align:left;vertical-align:top}td:nth-child(6),td:nth-child(10){white-space:nowrap}th{border-top:1px solid #000;border-bottom:1px solid #000}
img{display:block;max-width:100%;margin:.5em auto 1.2em}.keep{page-break-inside:avoid}.cover{page-break-after:always;padding-top:4cm}"""
STATUS = "This is a non-peer-reviewed preprint submitted to EarthArXiv. It has not been submitted to a journal."


def values():
    sys.path.insert(0, str(HERE.parent / "analysis"))
    from report import when
    d = json.loads((RES / "results.json").read_text())
    p = d["posthoc"] = json.loads((RES / "posthoc.json").read_text())
    st = {s: d[s]["stations"] for s in ("heat", "cold")}
    days = {s: {k: v["days"] for k, v in st[s].items()} for s in st}
    ok = [min(v["low"] for s in st for v in st[s].values()) > 0, max(v["days"] for s in st for v in st[s].values()) < 100,
          min(d[s]["median"]["low"] for s in st) > 3, all(min(q, key=q.get) == "suttsu" and max(q, key=q.get) == "ishigaki" for q in days.values()),
          round(d["heat"]["median"]["days"]) == 9, round(d["cold"]["median"]["days"]) == 11]
    if not all(ok):
        raise ValueError(f"the text does not match the results: {ok}")
    rise = lambda k: st["heat"][k]["higan_now"] - st["heat"][k]["higan_then"]
    if not (1.7 < rise("ishigaki") / rise("suttsu") < 2.3 and 5.5 < days["heat"]["ishigaki"] / days["heat"]["suttsu"] < 6):
        raise ValueError("the comparison of Suttsu and Ishigakijima does not match")
    long = {"Oct": "October", "Mar": "March"}
    full = lambda t: f"{t.split()[0]} {long[t.split()[1]]}"
    d["x"] = {"autumn_date": full(when(d["heat"]["median"]["days"], "heat")), "spring_date": full(when(d["cold"]["median"]["days"], "cold")),
              "missing": max(n for v in d["missing_days"].values() for n in v), "gap": max(d["largest_gap_from_published_normal"].values()),
              "suttsu_rise": rise("suttsu"), "ishigaki_rise": rise("ishigaki"),
              **{f"{s}_{n}": f(days[s].values()) for s in st for n, f in (("min", min), ("max", max))},
              "then_max": max(abs(p[s]["same_calculation_in_1901_1930"][e]) for s in st for e in ("smallest", "largest")),
              **{f"low_{s}": p[s]["median_if_early_records_read"]["-0.5"] for s in st}, **{f"high_{s}": p[s]["median_if_early_records_read"]["+0.5"] for s in st},
              **{f"block_low_{s}": min(b["low"] for b in p[s]["blocks_of_years"].values()) for s in st}}
    return d


def fill(text, data):
    def put(m):
        v = data
        for part in m.group(1).split("."):
            v = v[int(part)] if isinstance(v, list) else v[part]
        return FORMATS[m.group(2)](v)
    out = HOLE.sub(put, text)
    if "{{" in out:
        raise ValueError("埋まっていない所がある")
    return out


def pdf(text):
    import markdown
    from weasyprint import HTML
    body = re.sub(r"ORCID: (\d{4}(?:-\d{3}[\dX]){3})", r'ORCID: <a href="https://orcid.org/\1">https://orcid.org/\1</a>', markdown.markdown(text))

    def put(m):
        p = HERE / m.group(2)
        return markdown.markdown(p.read_text(), extensions=["tables"]) if m.group(1) == "Table" else f'<img src="{p.resolve().as_uri()}">'
    body = re.sub(r"<p>\[\[(Table|Figure) \d+: (.+?)\]\]</p>", put, body)
    body = re.sub(r"(<p><strong>(?:Table|Figure) \d+\.</strong>.*?</p>\s*(?:<table>.*?</table>|<img [^>]*>))", r'<div class="keep">\1</div>', body, flags=re.S)
    head = body[:body.index("<p>Running title")]
    HTML(string=f'<html lang="en"><head><meta charset="utf-8"><title>The temperature of higan, then and now</title><style>{CSS}</style></head><body><div class="cover">{head}<p><strong>{STATUS}</strong></p></div>{body}</body></html>').write_pdf(HERE / "manuscript.pdf")


if __name__ == "__main__":
    text = fill((HERE / "template.md").read_text(), values())
    if "--check" in sys.argv:
        sys.exit(0 if (HERE / "manuscript.md").read_text() == text else "保存した原稿と違う")
    (HERE / "manuscript.md").write_text(text)
    pdf(text)
