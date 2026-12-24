"""Make results/results.json. --check recomputes and compares with the saved file."""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "analysis"))
import core


def digest():
    h = hashlib.sha256()
    for p in [*sorted((R / "data/raw").glob("*.csv")), R / "data/normals.csv"]:
        h.update(p.name.encode() + p.read_bytes())
    return h.hexdigest()


def published():
    """Normals published by the agency, station -> 365 days"""
    out = {k: np.full(365, np.nan) for k in core.STATIONS}
    with open(R / "data/normals.csv", newline="") as f:
        for r in csv.DictReader(f):
            if (r["month"], r["day"]) != ("2", "29"):
                out[r["station"]][core.day_index(int(r["month"]), int(r["day"]))] = float(r["tavg"])
    return out


def main():
    if digest() != json.loads((R / "DATA-SOURCES.json").read_text())["sha256"]:
        sys.exit("the data differ from the files recorded in DATA-SOURCES.json")
    tables = [(core.read(R / "data/raw", k, core.THEN), core.read(R / "data/raw", k, core.NOW)) for k in core.STATIONS]
    pub = published()
    out = {s: core.analyse(tables, s) for s in ("heat", "cold")}
    for s in out:
        out[s]["stations"] = dict(zip(core.STATIONS, out[s]["stations"]))
    out["missing_days"] = {k: [int(np.isnan(t).sum()) for t in pair] for k, pair in zip(core.STATIONS, tables)}
    out["largest_gap_from_published_normal"] = {k: float(np.nanmax(abs(core.normal(t[1]) - pub[k]))) for k, t in zip(core.STATIONS, tables)}
    text = json.dumps(out, indent=1) + "\n"
    target = R / "results/results.json"
    if "--check" in sys.argv:
        sys.exit(0 if target.read_text() == text else "differs from the saved results")
    if target.exists():
        sys.exit("results already exist; not overwritten")
    target.write_text(text)


if __name__ == "__main__":
    main()
