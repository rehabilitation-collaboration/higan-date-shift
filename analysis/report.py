"""Make the table and the figure from results.json."""
import json
from datetime import date, timedelta
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "analysis"))
import core

# degrees north, station list of the Japan Meteorological Agency, read on 24 December 2026
LATITUDE = {"abashiri": 44.0, "nemuro": 43.3, "suttsu": 42.8, "yamagata": 38.3, "ishinomaki": 38.4, "fushiki": 36.8, "choshi": 35.7,
            "sakai": 35.5, "hamada": 34.9, "hikone": 35.3, "tadotsu": 34.3, "naze": 28.4, "ishigaki": 24.3}
ORDER = sorted(LATITUDE, key=LATITUDE.get, reverse=True)
NAME = lambda k: "Ishigakijima" if k == "ishigaki" else k.capitalize()
SIDES = (("heat", 1, "#b3402a"), ("cold", -1, "#1f4e79"))


def num(v):
    return f"{v:.1f}".replace("-", "−")


def when(days, season):
    """Calendar date (nearest day) of a shift, from the mean equinox date of 1991-2020"""
    i = core.equinox_index(core.NOW, season).mean() + (days if season == "heat" else -days)
    d = date(2001, 1, 1) + timedelta(round(i))
    return f"{d.day} {d.strftime('%b')}"


def table1(d):
    head = ["Station", "Latitude, °N", "Autumn higan, 1901–1930, °C", "Autumn higan, 1991–2020, °C", "Days later (95% CI)", "Date now",
            "Spring higan, 1901–1930, °C", "Spring higan, 1991–2020, °C", "Days earlier (95% CI)", "Date now"]
    rows = []
    for k in ORDER:
        row = [NAME(k), f"{LATITUDE[k]:.1f}"]
        for s, _, _ in SIDES:
            v = d[s]["stations"][k]
            row += [num(v["higan_then"]), num(v["higan_now"]), f"{num(v['days'])} ({num(v['low'])} to {num(v['high'])})", when(v["days"], s)]
        rows.append(row)
    row = ["Median of 13 stations (main results)", ""]
    for s, _, _ in SIDES:
        m = d[s]["median"]
        row += ["", "", f"{num(m['days'])} ({num(m['low'])} to {num(m['high'])})", when(m["days"], s)]
    return "\n".join("| " + " | ".join(x) + " |" for x in [head, ["---"] * len(head), *rows, row]) + "\n"


def figure(d, path):
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig, axes = plt.subplots(1, 2, figsize=(6.9, 4.4), sharey=True, gridspec_kw={"wspace": .06})
    for ax, (s, sg, c), title in zip(axes[::-1], SIDES, ("Autumn", "Spring")):
        ax.axvspan(-3, 3, color="#e8edf2", lw=0)
        ax.axvline(0, color="#777", lw=.8)
        rows = [(NAME(k), d[s]["stations"][k], False) for k in ORDER] + [("Median of 13 stations", d[s]["median"], True)]
        for y, (_, v, main) in enumerate(reversed(rows)):
            y = y - .4 if main else y
            ax.plot([sg * v["low"], sg * v["high"]], [y, y], color=c, lw=2.2 if main else 1.2)
            ax.plot(sg * v["days"], y, "D" if main else "o", color=c, ms=6.5 if main else 4.5)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel(f"Days from the {title.lower()} equinox")
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(axis="y", length=0)
    axes[1].set_xlim(-4, 27); axes[0].set_xlim(-37, 4)
    axes[0].set_yticks([-.4, *range(1, len(ORDER) + 1)], ["Median of 13 stations", *[NAME(k) for k in reversed(ORDER)]])
    fig.savefig(path, dpi=300, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def main():
    d = json.loads((R / "results/results.json").read_text())
    (R / "results/table1.md").write_text(table1(d))
    figure(d, R / "results/figure1.png")


if __name__ == "__main__":
    main()
