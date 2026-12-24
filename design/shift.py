"""Can 30 + 30 years at 13 stations tell how many days a temperature has moved? Artificial seasons with the residual weather
of eight earlier stations; no result of the study stations is computed. Usage: python shift.py <raw folder of eight stations>"""
import json, sys
from pathlib import Path
import numpy as np
from feasibility import HALF, residuals
from normals import smooth

rng, N, REPS, NB = np.random.default_rng(20261225), 13, 80, 400
EQ, d = {"heat": 265, "cold": 79}, np.arange(365)
r = residuals(sys.argv[1]); r = r - r.mean(1, keepdims=True)
t = np.arange(r.shape[1]) - (r.shape[1] - 1) / 2                         # remove the warming of 1952-2025 (one line per station and season)
for q in range(0, 365, 73):
    m = r[:, :, q:q + 73].mean(2)
    r[:, :, q:q + 73] -= ((m @ t) / (t @ t))[:, None, None] * t[None, :, None]
amp = np.array(list(HALF.values()))


def cross(c, level, season):
    """Day (from the peak on) when a heat-like curve first falls to level; linear between days. c: ... x 365, peak near the middle."""
    k = c.argmax(-1)[..., None]
    below = (c <= level[..., None]) & (np.arange(c.shape[-1]) >= k)
    i = below.argmax(-1)
    a, b = np.take_along_axis(c, (i - 1)[..., None], -1)[..., 0], np.take_along_axis(c, i[..., None], -1)[..., 0]
    return np.where(c.max(-1) <= level, -np.inf, i - 1 + (a - level) / (a - b))      # -inf: the season no longer gets that hot or cold


def shift(old, new, season):
    """Days towards the warm side. Curves are rolled so that the peak or trough lies well inside the year."""
    s, roll = (1, 0) if season == "heat" else (-1, 120)
    o, n = np.roll(s * smooth(old), roll, -1), np.roll(s * smooth(new), roll, -1)
    e = EQ[season] + roll
    level = o[..., e - 3:e + 4].mean(-1)
    return s * (cross(n, level, season) - e)          # days from the equinox


WARM = [float(w) for w in sys.argv[2:]] or [0.0, 1.0, 1.5]
out = []
for season in EQ:
    for warm in WARM:
        est, wy, wb, hy, hb, never = [], [], [], [], [], []
        for _ in range(REPS):
            st = np.append(rng.integers(0, 7, N - 2), [7, 7]); lag = rng.uniform(30, 50, N)[:, None]
            top = {"heat": 171, "cold": -10}[season] + lag
            base = amp[st][:, None] * np.cos(2 * np.pi * (d - top) / 365) * (1 if season == "heat" else -1)
            truth = np.median(shift(base, base + warm, season)); never.append(np.isinf(shift(base, base + warm, season)).mean())
            y = rng.integers(0, r.shape[1], (2, 30))                      # same years at every station
            A, B = base[:, None] + r[st][:, y[0]], base[:, None] + warm + r[st][:, y[1]]
            b1, b2 = rng.multinomial(30, np.ones(30) / 30, (2, NB)) / 30
            est.append(np.median(shift(A.mean(1), B.mean(1), season)) - truth)
            bs = shift(np.einsum("by,syd->bsd", b1, A), np.einsum("by,syd->bsd", b2, B), season)   # draw x station
            l, h = np.percentile(np.median(bs, 1), [2.5, 97.5]); wy.append(h - l); hy.append(l <= truth <= h)
            both = np.take_along_axis(bs, rng.integers(0, N, (NB, N)), 1); both = np.median(both, 1)
            l, h = np.percentile(both, [2.5, 97.5]); wb.append(h - l); hb.append(l <= truth <= h)
        out.append(dict(season=season, warming=warm, true_days=round(float(truth), 1), never=round(float(np.mean(never)), 3), bias=round(float(np.mean(est)), 2), sd=round(float(np.std(est)), 2),
                        years=dict(width=round(float(np.mean(wy)), 2), coverage=float(np.mean(hy))), years_and_stations=dict(width=round(float(np.mean(wb)), 2), coverage=float(np.mean(hb)))))
        print(out[-1], flush=True)
Path(__file__).with_name("shift" + "_".join([""] + sys.argv[2:]) + ".json").write_text(json.dumps(out, indent=1))
