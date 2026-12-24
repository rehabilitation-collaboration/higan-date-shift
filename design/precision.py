"""Width of the 95% interval of the weakening (deg C), from artificial seasons with the residual weather of eight earlier stations.
Usage: python precision.py <raw folder of the eight stations>"""
import json, sys
from pathlib import Path
import numpy as np
from feasibility import EQ, HALF, SPAN, residuals, run_means

rng, YEARS, BLOCK = np.random.default_rng(20261225), 128, 8
r, out = residuals(sys.argv[1]), []
amp = np.array(list(HALF.values()))[:, None, None]
pick = lambda n, size: ((rng.integers(0, n, (*size, YEARS // BLOCK))[..., None] + np.arange(BLOCK)) % n).reshape(*size, YEARS)
for s, (lo, hi) in SPAN.items():
    d, flat, n = np.arange(lo, hi + 1), r.reshape(len(r), -1), r.shape[1]
    z = np.stack([flat[:, y * 365 + lo - 1:y * 365 + hi] for y in range(1, n)], 1) * (1 if s == "heat" else -1)
    for lag in (30, 40, 50):
        top = {"heat": 172, "cold": -9}[s] + lag
        c = np.cos(2 * np.pi * (d - top) / 365)
        x = amp * c + z
        week = run_means(x, 7)[..., EQ[s] - 3 - lo]
        drop = run_means(x, 31).max(-1) - week
        curve = (amp[:, 0, 0] * (run_means(c, 31).max() - run_means(c, 7)[EQ[s] - 3 - lo]))
        sample = drop[:, pick(drop.shape[1], (300,))]                        # station x repeat x year
        truth, hit, width = drop.mean(1), [], []
        for k in range(300):
            b = sample[:, k][:, pick(YEARS, (500,))].mean(-1)
            l, h = np.percentile(b, [2.5, 97.5], axis=1)
            hit.append((l <= truth) & (truth <= h)); width.append(h - l)
        out.append(dict(season=s, lag=lag, mean=truth.round(2).tolist(), without_weather=curve.round(2).tolist(),
                        ci_width=np.mean(width, 0).round(2).tolist(), coverage=np.mean(hit, 0).round(2).tolist(), sd_year=drop.std(1).round(2).tolist()))
        print(out[-1])
Path(__file__).with_name("precision.json").write_text(json.dumps(out, indent=1))
