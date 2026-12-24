# When does the temperature of early 20th-century higan come today?

Code, plan and results for "When does the temperature of early 20th-century higan come today? A Japanese equinox proverb and
daily temperatures at 13 stations" (`paper/manuscript.pdf`). This is a new study. It does not correct or replace the retracted
paper EarthArXiv doi:10.31223/X5XZ0F.

## What was fixed before the calculation

`MEANING.md` (the meaning of the proverb) and `DESIGN.md` (the question, the measure and what we already knew), both in Japanese,
were last changed in `aa106c4`. The code was committed as `9fed7a8` and the first and only run of the main analysis as `7016741`.
`PLAN-DEVIATIONS.md` (in Japanese) lists what was added later. These dates come from the commits only. The study was not registered.

## Run

With Python 3.14, in a git clone:

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python analysis/run.py --check && .venv/bin/python analysis/posthoc.py && .venv/bin/python analysis/report.py &&
  .venv/bin/python paper/build.py && .venv/bin/python -m pytest tests &&
  git diff --exit-code HEAD -- results/results.json results/posthoc.json results/table1.md paper/manuscript.md
```

## Data

The temperatures are not included. Source: Japan Meteorological Agency (https://www.data.jma.go.jp/stats/etrn/), processed by the
author. `run.py` reads one file per station and year, `data/raw/<station>_<year>.csv` (columns `date` and `tavg`, the text of the
daily mean temperature as shown by the agency), for 1901-1930 and 1991-2020, made by
`analysis/download.py` (about 9,400 pages at 1-second intervals), and `data/normals.csv`, made by `analysis/normals_page.py`. It stops if the values differ from those we used (`DATA-SOURCES.json`).

## Files

- `design/`: simulations made before the calculation; `gate/`: answers of outside checkers to five versions of the measure
- `analysis/`, `tests/`, `results/`, `paper/`: the analysis, its tests, its output and the paper
- `DESIGN-RESULTS.md`, `PLAN.md`, `check/`: working notes in Japanese
