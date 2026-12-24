"""Error of "fall from the highest day of the 30-year normal to the higan week" when the normal is made as the Japan
Meteorological Agency makes it (30-year mean of each day, 9-day running mean three times). Artificial seasons only.
Usage: python normals.py <raw folder of eight earlier stations>"""
import json, sys
from pathlib import Path
import numpy as np
from feasibility import HALF, residuals

EQ = {"heat": 266, "cold": 80}
rng = np.random.default_rng(20261225)


def smooth(x):
    for _ in range(3):
        x = sum(np.roll(x, k, -1) for k in range(-4, 5)) / 9
    return x


def fall(curve, season):
    s = 1 if season == "heat" else -1
    e = EQ[season] - 1
    return (s * curve).max(-1) - (s * curve[..., e - 3:e + 4]).mean(-1)


def main():
    r, out, d = residuals(sys.argv[1]), [], np.arange(1, 366)
    for season in EQ:
        for lag in (30, 40, 50, 60):
            top = {"heat": 172, "cold": -9}[season] + lag
            for i, (k, a) in enumerate(HALF.items()):
                base = a * np.cos(2 * np.pi * (d - top) / 365) * (1 if season == "heat" else -1)
                truth, est, hit, width, fixed, fw = float(fall(smooth(base), season)), [], [], [], [], []
                for _ in range(100):
                    y = r[i][rng.integers(0, r.shape[1], 30)]
                    b = smooth(base + y[rng.integers(0, 30, (300, 30))].mean(1))
                    est.append(fall(smooth(base + y.mean(0)), season))
                    l, h = np.percentile(fall(b, season), [2.5, 97.5])
                    hit.append(l <= truth <= h); width.append(h - l)
                    s, c = (1 if season == "heat" else -1), smooth(base + y.mean(0))
                    top_day, e = int((s * c).argmax()), EQ[season] - 1
                    l, h = np.percentile(s * (b[:, top_day] - b[:, e - 3:e + 4].mean(1)), [2.5, 97.5])
                    fixed.append(l <= truth <= h); fw.append(h - l)
                out.append(dict(season=season, lag=lag, station=k, truth=round(truth, 2), bias=round(float(np.mean(est)) - truth, 2),
                                sd=round(float(np.std(est)), 2), ci_width=round(float(np.mean(width)), 2), coverage=float(np.mean(hit)), fixed_day_coverage=float(np.mean(fixed)), fixed_day_width=round(float(np.mean(fw)), 2)))
    Path(__file__).with_name("normals.json").write_text(json.dumps(out, indent=1))
    for s in EQ:
        q = [x for x in out if x["season"] == s]
        print(s, {k: (min(x[k] for x in q), max(x[k] for x in q)) for k in ("truth", "bias", "sd", "ci_width", "coverage", "fixed_day_coverage", "fixed_day_width")}, "means", *(round(np.mean([x[k] for x in q]), 3) for k in ("bias", "coverage", "fixed_day_coverage")))


if __name__ == "__main__":
    main()
