"""Checks added after the results were seen. Writes results/posthoc.json."""
import json, sys
from pathlib import Path
import numpy as np

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "analysis"))
import core


def block_weights(rng, nboot, size):
    start = rng.integers(0, 30, (2, nboot, 30 // size))
    years = ((start[..., None] + np.arange(size)) % 30).reshape(2, nboot, 30)
    return (years[..., None] == np.arange(30)).sum(2).astype(float)


def main():
    tables = [(core.read(R / "data/raw", k, core.THEN), core.read(R / "data/raw", k, core.NOW)) for k in core.STATIONS]
    out, n = {}, len(tables)
    for s in ("heat", "cold"):
        rng = np.random.default_rng(core.SEED)
        point = np.array([core.shift(core.normal(a), core.normal(b), s)[0] for a, b in tables])
        blocks = {}
        w = rng.multinomial(30, np.full(30, 1 / 30), (2, core.NBOOT)).astype(float)
        years_only = core.interval(np.median([core.shift(core.normal(a, w[0]), core.normal(b, w[1]), s) for a, b in tables], axis=0))
        sign = 1 if s == "heat" else -1
        then = [sign * (core.crossing(core.normal(a), core.higan_level(core.normal(a), core.THEN, s), s)[0] - core.equinox_index(core.THEN, s).mean()) for a, _ in tables]
        for size in (3, 5, 10):
            w = block_weights(rng, core.NBOOT, size)
            boot = np.array([core.shift(core.normal(a, w[0]), core.normal(b, w[1]), s) for a, b in tables])
            pick = rng.integers(0, n, (core.NBOOT, n))
            blocks[str(size)] = core.interval(np.median(boot[pick, np.arange(core.NBOOT)[:, None]], axis=1))
        out[s] = {"without_one_station": [float(min(v)) if f == 0 else float(max(v)) for f, v in enumerate([[np.median(np.delete(point, i)) for i in range(n)]] * 2)],
                  "mean": float(point.mean()), "smallest": float(point.min()), "largest": float(point.max()), "blocks_of_years": blocks,
                  "same_13_stations_years_only": years_only,
                  "same_calculation_in_1901_1930": {"median": float(np.median(then)), "smallest": float(min(then)), "largest": float(max(then))},
                  "median_if_early_records_read": {f"{e:+.1f}": float(np.median([core.shift(core.normal(a) - e, core.normal(b), s)[0] for a, b in tables]))
                                                   for e in (-0.5, 0.5)},   # error of the early records, degrees
                  "median_warming_of_higan": float(np.median([core.higan_level(core.normal(b), core.NOW, s) - core.higan_level(core.normal(a), core.THEN, s) for a, b in tables]))}
    (R / "results/posthoc.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
