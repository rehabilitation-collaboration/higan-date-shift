"""Artificial seasons (sine curve + residual weather of eight earlier stations) through the planned measure.
Prints nothing about the 15 study stations. Usage: python feasibility.py <raw folder of the eight stations>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

HALF = {"sapporo": 13, "sendai": 11.5, "tokyo": 11, "nagoya": 12, "osaka": 12, "hiroshima": 12, "fukuoka": 11, "naha": 6}
EQ = {"heat": 266, "cold": 80}
SPAN = {"heat": (105, 350), "cold": (-90, 151)}


def residuals(folder):
    out = []
    for k in HALF:
        s = pd.read_csv(Path(folder) / f"{k}_daily.csv", parse_dates=["date"]).set_index("date").tavg
        s = s.reindex(pd.date_range("1952-01-01", "2025-12-31")).interpolate(limit=5)
        s = s[~((s.index.month == 2) & (s.index.day == 29))]
        a = s.to_numpy().reshape(-1, 365)
        f = np.fft.rfft(np.nanmean(a, 0)); f[5:] = 0
        out.append((a - np.fft.irfft(f, 365)).ravel())
    return np.nan_to_num(np.array(out)).reshape(len(HALF), -1, 365)


def run_means(x, n):
    c = np.concatenate([np.zeros(x.shape[:-1] + (1,)), np.cumsum(x, -1)], -1)
    return (c[..., n:] - c[..., :-n]) / n


def measure(x, first, eq, peak=31, week=7):
    """x: heat-like (cold is negated), last axis = days from `first`. Returns last day - equinox, weakening."""
    m, w = run_means(x, peak), run_means(x, week)
    i = m.argmax(-1)[..., None]
    pos = np.arange(w.shape[-1])
    inside = (pos >= i) & (pos <= i + peak - week)
    low = np.where(inside, w, np.inf).min(-1)[..., None]
    last = np.where(w >= low, pos, -1).max(-1) + week - 1 + first
    return last - eq, m.max(-1) - w[..., eq - 3 - first]


def main(folder):
    r, out = residuals(folder), []
    amp = np.array(list(HALF.values()))[:, None, None]
    for s in SPAN:
        lo, hi = SPAN[s]; d = np.arange(lo, hi + 1)
        flat = r.reshape(len(r), -1); n = r.shape[1]
        z = np.stack([flat[:, y * 365 + lo - 1:y * 365 + hi] for y in range(1, n)], 1)
        for lag in (20, 30, 40, 50, 60, 70):
            top = {"heat": 172, "cold": -9}[s] + lag          # solstice + lag
            x = amp * np.cos(2 * np.pi * (d - top) / 365) + (z if s == "heat" else -z)
            e, drop = measure(x, lo, EQ[s])
            share = (e <= 3).mean(1)
            out.append(dict(season=s, lag=lag, by_higan=[round(float(v), 2) for v in share], mean=round(float(share.mean()), 3),
                            median_last=float(np.median(e)), drop=[round(float(v), 1) for v in drop.mean(1)]))
            print(out[-1])
    json.dump(out, open(Path(__file__).parent / "feasibility.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
