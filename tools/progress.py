"""Live progress bars for the Gemma tests (read only). Ctrl+C closes the view; the tests keep running.   python -I progress.py [once]"""
import json, os, sys, time
from pathlib import Path
R = Path(__file__).resolve().parent.parent; O = R / "build/model_tests"
sys.stdout.reconfigure(encoding="utf-8")
S = {"retest": ("weak questions", "tests/retest.json"), "all": ("8 long repairs", "tests/repairs_all.json"), "mine": ("main questions", "tests/questions.json"), "holdout": ("separate questions", "tests_holdout/questions.json")}
def total(s):
    d = json.loads((R / S[s][1]).read_text(encoding="utf-8")); return sum(len(c["turns"]) for c in d) if s == "all" else len(d)
def show():
    L = [f"Gemma 4 12B tests   {time.strftime('%I:%M:%S %p')}", ""]
    logs = sorted((p for p in O.glob("g[A-Z]*_*.log") if p.stem.split("_")[-1] in S), key=lambda p: p.stat().st_mtime)[-8:]
    for log in sorted(logs):
        name, s = log.stem.rsplit("_", 1); x = [l for l in log.read_text(encoding="utf-8", errors="ignore").splitlines() if " tok " in l or " s ctx " in l]
        n, t = len(x), total(s); b = int(30 * min(n, t) / t); age = time.time() - log.stat().st_mtime; start = log.stat().st_birthtime
        left = f"about {max(1, round((log.stat().st_mtime - start) / n * (t - n) / 60))} min left" if n else "starting"
        L.append(f"{name:10} {S[s][0]:19} [{'#' * b}{'.' * (30 - b)}] {n:3}/{t:<3} {100 * n // t:3}%  {'done' if n >= t else left if age < 400 else 'stopped'}")
    return "\n".join(L)
while True:
    t = show()
    if len(sys.argv) > 1: print(t); break
    os.system("cls"); print(t); time.sleep(5)
