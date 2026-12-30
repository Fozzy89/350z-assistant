"""End-to-end check: every number and word printed on a manual page must appear in the finished files under that page.
Usage: python -I kb_vs_pdf.py <build/fsm> <knowledge/manual> <pdf dir> <pdftotext.exe>"""
import collections, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
build, kb, pdfs, exe = map(Path, sys.argv[1:5])
sys.stdout.reconfigure(encoding="utf-8")
NUM = re.compile(r"\d+(?:\.\d+)?"); WORD = re.compile(r"[A-Za-z]{4,}")
have_n, have_w = collections.defaultdict(set), collections.defaultdict(set)
blocks = 0
for f in kb.rglob("*.md"):
    for b in re.split(r"(?m)^# ", f.read_text(encoding="utf-8"))[1:]:
        m = re.match(r"\[([A-Z]+-\d+)(?: to [A-Z]+-\d+)?\]", b); blocks += 1
        if m and "overview of this file" not in b.split("\n", 1)[0]:
            have_n[m[1]] |= set(NUM.findall(b)); have_w[m[1]] |= {w.lower() for w in WORD.findall(b)}
def text(sec):
    return sec, subprocess.run([str(exe), "-enc", "UTF-8", "-layout", str(pdfs / f"{sec}.pdf"), "-"], capture_output=True).stdout.decode("utf-8", "replace").split("\f")
secs = [p.stem for p in sorted((build / "pages").glob("*.json"))]
with ThreadPoolExecutor(12) as ex: T = dict(ex.map(text, secs))
bad, nopage, tot = [], [], 0
for s in secs:
    for pg in json.loads((build / "pages" / f"{s}.json").read_text(encoding="utf-8")):
        lab = pg["label"]; t = T[s][pg["pdf_page"] - 1]; tot += 1
        if lab not in have_n: nopage.append((lab, len(t.split()))); continue
        t = re.sub(r"\b[A-Z]{2,4}[0-9][0-9A-Z]{4}\b", " ", t)      # internal page codes in the margin
        t = re.sub(r"PFP?:[0-9A-Z]{5}", " ", t)                    # parts group code
        half = {x.lower() for ln in t.split("\n") for x in re.findall(r"([A-Za-z]+)-(?:\s|$)", ln)}
        n = collections.Counter(NUM.findall(t)); w = {x.lower() for x in WORD.findall(t)}
        mn = [x for x in n if x not in have_n[lab]]; mw = sorted(w - have_w[lab])
        skip = {"2007", "350", "2006", lab.split("-")[1]}; skip |= set(re.findall(r"\d+", pg.get('running') or ''))
        mn = [x for x in mn if x not in skip]; mw = [x for x in mw if x not in {"revision", "november"} and x not in half and not any(y.endswith(x) for y in have_w[lab])]
        if mn or len(mw) > 3: bad.append((lab, mn, mw))
print(tot, "pages,", blocks, "blocks;", len(nopage), "pages with no block;", len(bad), "pages with something missing")
print("NO BLOCK", nopage)
for b in sorted(bad, key=lambda b: -len(b[1])): print(b[0], "NUM", b[1][:25], "WORDS", b[2][:12], len(b[2]))
