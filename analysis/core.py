"""Measures fixed in DESIGN.md. season: "heat" (autumn equinox) or "cold" (spring equinox)."""
import csv, re
from datetime import date
import numpy as np
from equinox import equinox

STATIONS = ["abashiri", "nemuro", "suttsu", "yamagata", "ishinomaki", "fushiki", "choshi", "sakai", "hamada", "hikone",
            "tadotsu", "naze", "ishigaki"]
THEN, NOW = range(1901, 1931), range(1991, 2021)
NBOOT, SEED = 4000, 20261225
ROLL = {"heat": 0, "cold": 120}      # days by which the year is turned for cold, so that the trough and the spring rise lie inside it


def value(text):
    """Cell text to degrees. ")" is used; "]", "×", "///" and blanks are missing."""
    m = re.fullmatch(r"(-?\d+\.\d)\s*\)?", text.strip())
    return float(m.group(1)) if m else np.nan


def read(folder, key, years):
    """year x 365 days; 29 February is left out, as in the normals of the Japan Meteorological Agency"""
    out = np.full((len(years), 365), np.nan)
    for i, y in enumerate(years):
        with open(folder / f"{key}_{y}.csv", newline="") as f:
            for r in csv.DictReader(f):
                _, m, d = map(int, r["date"].split("-"))
                if (m, d) != (2, 29):
                    out[i, day_index(m, d)] = value(r["tavg"])
    return out


def day_index(month, day):
    return date(2001, month, day).timetuple().tm_yday - 1


def smooth(x):
    """9-day running mean, three times, around the year"""
    for _ in range(3):
        x = sum(np.roll(x, k, -1) for k in range(-4, 5)) / 9
    return x


def normal(table, weights=None):
    """Smoothed daily normal. weights: draw x year (how often each year was drawn)."""
    w = np.ones((1, len(table))) if weights is None else weights
    ok = ~np.isnan(table)
    out = smooth((w @ np.where(ok, table, 0)) / (w @ ok))
    return out[0] if weights is None else out


def equinox_index(years, season):
    return np.array([day_index(d.month, d.day) for d in (equinox(y, season) for y in years)])


def higan_level(curve, years, season):
    """Mean of the normal over the seven days of higan, averaged over the equinox dates of the period"""
    e = equinox_index(years, season)
    return curve[..., e[:, None] + np.arange(-3, 4)].mean((-2, -1))


def crossing(curve, level, season):
    """Day of the year (0 = 1 January, fractional) on which the curve first comes back to the level after its peak or trough.
    -inf if it never gets that hot or cold."""
    s, roll = (1 if season == "heat" else -1), ROLL[season]
    c, lv = np.roll(s * curve, roll, -1), np.atleast_1d(s * level)
    c = np.atleast_2d(c)
    after = np.arange(365) > c.argmax(-1)[:, None]
    i = ((c <= lv[:, None]) & after).argmax(-1)
    r = np.arange(len(c))
    a, b = c[r, i - 1], c[r, i]
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(c.max(-1) <= lv, -np.inf, i - 1 + (a - lv) / (a - b)) - roll


def shift(then, now, season):
    """Days from the equinox to the day on which the old higan temperature now comes, positive towards the warm side"""
    s = 1 if season == "heat" else -1
    return s * (crossing(now, higan_level(then, THEN, season), season) - equinox_index(NOW, season).mean())


def interval(v):
    """Percentile interval that also works when some values are infinite"""
    lo, hi = np.percentile(v, [2.5, 97.5], method="inverted_cdf")
    return {"low": float(lo), "high": float(hi)}


def analyse(tables, season, nboot=NBOOT, seed=SEED):
    """tables: list of (then, now) arrays, year x 365. The same years are drawn for every station."""
    rng, n = np.random.default_rng(seed), len(tables)
    w = rng.multinomial(30, np.full(30, 1 / 30), (2, nboot)).astype(float)
    point, boot, levels, today = [], [], [], []
    for then, now in tables:
        a, b = normal(then), normal(now)
        point.append(float(shift(a, b, season)[0]))
        levels.append(float(higan_level(a, THEN, season))); today.append(float(higan_level(b, NOW, season)))
        boot.append(shift(normal(then, w[0]), normal(now, w[1]), season))
    boot = np.array(boot)
    pick = rng.integers(0, n, (nboot, n))
    med = np.median(boot[pick, np.arange(nboot)[:, None]], axis=1)
    return {"median": {"days": float(np.median(point)), **interval(med)},
            "stations": [{"days": p, **interval(q), "higan_then": lv, "higan_now": t} for p, q, lv, t in zip(point, boot, levels, today)]}
