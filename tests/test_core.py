import sys
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "analysis"))
import core
from equinox import equinox_time

DAYS = np.arange(365)


def year(peak_day, mean=15.0, amp=12.0):
    return mean + amp * np.cos(2 * np.pi * (DAYS - peak_day) / 365)


def table(curve):
    return np.tile(curve, (30, 1))


def test_a_curve_moved_by_ten_days_is_found_in_both_seasons():
    e_then, e_now = (core.equinox_index(y, "heat").mean() for y in (core.THEN, core.NOW))
    late = float(core.shift(core.normal(table(year(215))), core.normal(table(year(225))), "heat")[0])
    assert late == pytest.approx(10 + e_then - e_now, abs=.2)
    e_then, e_now = (core.equinox_index(y, "cold").mean() for y in (core.THEN, core.NOW))
    early = float(core.shift(core.normal(table(year(215))), core.normal(table(year(205))), "cold")[0])
    assert early == pytest.approx(10 - e_then + e_now, abs=.2)


def test_warming_moves_both_seasons_to_the_warm_side():
    a = core.normal(table(year(215)))
    for s in ("heat", "cold"):
        assert core.shift(a, a + 1, s)[0] > 4 and core.shift(a, a - 1, s)[0] < -4


def test_cold_that_no_longer_comes_is_infinite_and_kept_in_the_median():
    t = [(table(year(230, 20, 3)), table(year(230, 24.5, 3)))] + [(table(year(215)), table(year(215, 16)))] * 4
    r = core.analyse(t, "cold", nboot=200)
    assert r["stations"][0]["days"] == np.inf and np.isfinite(r["median"]["days"])


def test_marks_and_leap_day(tmp_path):
    assert core.value("12.3 )") == 12.3 and core.value("-0.4") == -.4
    assert all(np.isnan(core.value(t)) for t in ("12.3 ]", "×", "///", ""))
    (tmp_path / "x_2020.csv").write_text("date,tavg\n2020-02-28,1.0\n2020-02-29,99.0\n2020-03-01,3.0\n")
    x = core.read(tmp_path, "x", [2020])[0]
    assert x[58] == 1 and x[59] == 3 and (~np.isnan(x)).sum() == 2


def test_missing_days_do_not_count_as_zero():
    t = table(year(215)); t[3, 100:140] = np.nan
    assert core.normal(t) == pytest.approx(core.normal(table(year(215))))


def test_interval_covers_no_change():
    rng, hit = np.random.default_rng(1), 0
    for _ in range(60):
        noise = lambda: np.repeat(rng.normal(0, 2, (30, 37)), 10, 1)[:, :365]
        r = core.analyse([(year(215) + noise(), year(215) + noise()) for _ in range(5)], "heat", nboot=300, seed=int(rng.integers(1e9)))
        hit += r["median"]["low"] <= 0.77 and r["median"]["high"] >= 0.77      # the equinox itself fell 0.77 days earlier in 1991-2020
    assert hit >= 52


def test_equinox_times_of_the_national_observatory():
    rows = [l.split() for l in (Path(__file__).parent / "naoj.txt").read_text().splitlines() if l and l[0] != "#"]
    for season, day, clock in rows:
        assert abs(equinox_time(int(day[:4]), season) - datetime.fromisoformat(f"{day}T{clock}")) < timedelta(minutes=3)
