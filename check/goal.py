"""ゴール宣誓の F1〜F5 を判定する。使い方: python3 -I check/goal.py F1"""
import hashlib, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
STYLE = Path.home() / "claude/analysis/preprint-audit-2026-12/format/style_check.py"


def git(*a):
    p = subprocess.run(["git", "-C", str(R), *a], capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else ""


def need(path):
    p = R / path
    if not p.is_file() or p.stat().st_size == 0:
        raise SystemExit(f"FAIL {path} が無い")
    return p


def f1():
    need("results/results.json")
    res = git("log", "--format=%H", "--reverse", "--", "results/results.json").splitlines()
    des = git("log", "--format=%H", "--", "DESIGN.md", "MEANING.md").splitlines()
    if not res or not des or git("status", "--porcelain", "--", "DESIGN.md", "MEANING.md", "results/results.json"):
        return "保存していない版がある"
    if des[0] == res[0] or subprocess.run(["git", "-C", str(R), "merge-base", "--is-ancestor", des[0], res[0]]).returncode:
        return "設計票の最後の変更が、結果より先ではない"


def f2():
    old = need("results/results.json").read_bytes()
    need("paper/template.md"); need("paper/manuscript.md")
    for c in ("analysis/run.py", "paper/build.py"):
        p = subprocess.run([str(R / ".venv/bin/python"), str(R / c), "--check"], capture_output=True, text=True)
        if p.returncode:
            return f"{c} の結果が保存した物と違う: {(p.stderr or p.stdout)[-300:]}"
    if (R / "results/results.json").read_bytes() != old:
        return "確かめの間に結果が書き換わった"


def f3():
    m = need("paper/manuscript.md")
    p = subprocess.run([sys.executable, "-I", str(STYLE), str(m)], capture_output=True, text=True)
    return None if p.returncode == 0 else (p.stdout + p.stderr)[-600:]


def f4():
    t = need("paper/manuscript.md").read_text()
    pats = {"撤回した版の番号": r"X5XZ0F", "撤回": r"retract", "前に見ていた": r"(had|already) (seen|examined|analy[sz]ed)"}
    miss = [n for n, p in pats.items() if not re.search(p, t, re.I)]
    return f"書いていない: {miss}" if miss else None


def f5():
    sha = hashlib.sha256(need("paper/manuscript.md").read_bytes()).hexdigest()
    for n in (1, 2):
        t = need(f"check/reader-{n}.txt").read_text()
        if sha not in t:
            return f"係 {n} が読んだのは今の原稿ではない"
        if any(x not in t for x in ("問い: 答えている", "意味: 曲げていない", "言い切り: していない")):
            return f"係 {n} の判定が合格でない"


why = {"F1": f1, "F2": f2, "F3": f3, "F4": f4, "F5": f5}[sys.argv[1]]()
print(f"FAIL {why}" if why else "PASS")
sys.exit(bool(why))
