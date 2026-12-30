"""Sheets written by hand from the manual: repairs (tools/sheets/jobs), fault finding (faults), "what if it goes wrong" (whatif).
Each stage becomes one self-contained block. Every number in a line that cites pages is checked against those pages;
a line with numbers and no page is reported unless it says "general advice" or "general trade knowledge".
Usage: python -I build_jobs.py <knowledge/manual> <knowledge/quick-reference>
       python -I build_jobs.py <knowledge/manual> --check FILE.txt [FILE.txt ...]   (checks and measures, writes nothing)
File format:  === Short name | Title | everyday words, comma separated
              --- stage title
              one step or fact per line, pages in brackets like [EM-51]; {LUG} = the wheel nut line"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib
sys.stdout.reconfigure(encoding="utf-8")
man = Path(sys.argv[1])
CHECK = sys.argv[2] == "--check"
SHEETS = Path(__file__).resolve().parent / "sheets"
LUG = "Wheel (lug) nuts: 108 N·m (11 kg-m, 80 ft-lb) [WT-39]"
KINDS = {"jobs": ("Job sheets", "Job sheet", "procedure step by step, how to, torques and values", "job"),
         "faults": ("Fault finding", "Fault finding", "symptom, causes and checks", "fault finding"),
         "whatif": ("When things go wrong", "When it goes wrong", "what to do", "what to do")}
REF = re.compile(r"\[([A-Z]{2,3}-\d+)\]")
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?(?:-\d+/\d+)?|\d+/\d+")
GENERAL = re.compile(r"general advice|general trade knowledge", re.I)
norm = lambda s: {x.replace(",", "") for x in NUM.findall(re.sub(r"(\d)- (\d)", r"\1-\2", s).replace("−", "-"))}
pages = {}
for f in man.rglob("*.md"):
    for b in re.split(r"(?m)^(?=# \[)", f.read_text(encoding="utf-8")):
        m = REF.match(b[2:])
        if m:
            pages.setdefault(m[1], []).append(b)
tok = None
if CHECK:
    from tokenizers import Tokenizer
    import search_sim
    tok = search_sim.tok()
    files = [Path(a) for a in sys.argv[3:]]
else:
    files = sorted(SHEETS.glob("*/*.txt"))

def parse(f):
    head, stages = None, []
    for l in f.read_text(encoding="utf-8").replace("{LUG}", LUG).splitlines():
        if l.startswith("=== "):
            head = [x.strip() for x in l[4:].split("|")]
        elif l.startswith("--- "):
            stages.append((l[4:].strip(), []))
        elif l.strip():
            stages[-1][1].append(l.strip())
    assert head and len(head) == 3 and stages, f"bad format: {f}"
    return *head, stages

bad = nl = big = blocks = 0
count = {}
if not CHECK:
    out = Path(sys.argv[2])
    for d, *_ in KINDS.values():
        (out / d).mkdir(parents=True, exist_ok=True)
        for f in (out / d).glob("*.md"):
            f.unlink()
REFIT = re.compile(r"install|torque|putting|back (in|on)|refit|first start|checks before", re.I)
for f in files:
    folder, label, tail, suffix = KINDS[f.parent.name]
    count[label] = count.get(label, 0) + 1
    short, title, ask, stages = parse(f)
    B = kblib.Blocks(620)
    for i, (st, lines) in enumerate(stages, 1):
        ref = next((r for l in lines for r in REF.findall(l)), "")
        if not ref:
            ref = "general advice"
        of = f", stage {i} of {len(stages)}" if len(stages) > 1 and label == "Job sheet" else f", part {i} of {len(stages)}" if len(stages) > 1 else ""
        head = f"[{ref}] {label}{of}: {title}" + (f" — {st}" if len(stages) > 1 else "") + f" — {tail}"
        B.start(head)
        refit = [k for k, (t, _) in enumerate(stages, 1) if REFIT.search(t)]
        if label == "Job sheet" and len(stages) > 1 and i in refit[-1:]:  # "all back on", "can I start it" must find this job, not another one
            B.add(f"Everyday words: {short}: installation and torques, checks before the first start, all back on, can I start it.")
        elif label == "Job sheet" and i in refit and i > 1:
            B.add(f"Everyday words: {short}: installation and torques, putting it back.")
        elif label == "Job sheet" and i == 1:  # the first search of a job is "job sheet X plan and removal"; one-block jobs also get "installation and torques"
            B.add(f"Everyday words: {ask}. {short}: plan and removal{', installation and torques' if len(stages) == 1 else ''}.")
        else:
            B.add(f"Everyday words: {ask}.")
        for l in lines:
            nl += 1
            cited = REF.findall(l)
            text = re.sub(r"\b[A-Z]{2,3}-\d+\b", "", REF.sub("", re.sub(r"^\d+\. ", "", l)))
            text = re.sub(r"FXE22HR-11|SAE 5W-30|SAE 75W-85|SAE 80W-90|DOT 3|No\. ?\d+|cylinder \d|6 coils|6 plugs|(?:[1-6](?:st|nd|rd|th)(?:,| and)? ?)+|\b[BCPU]\d{4}\b|VQ35HR|R200V?|12 ?V|2007|350Z|WD-40|HFC-134a|R-134a", "", text)
            if cited:
                have = set()
                for r in cited:
                    if r not in pages:
                        print("NO PAGE", f.name, r, "|", l[:120]); bad += 1
                    have |= norm("\n".join(pages.get(r, [])))
                miss = [x for x in norm(text) if x not in have]
                if miss and not GENERAL.search(l):
                    bad += 1; print("CHECK", f.name, cited, miss, "|", l[:200])
            elif norm(text) and not GENERAL.search(l):
                bad += 1; print("NUMBER WITHOUT PAGE", f.name, "|", l[:200])
            B.add(("" if re.match(r"\d+\. ", l) else "- ") + l, head + " (continued)")
        if i < len(stages) and label == "Job sheet":
            B.add(f'NOT THE END. For the next stage search: "job sheet {short.lower()} {stages[i][0]}".')
    txt = B.render()
    big = max(big, B.stats()[1]); blocks += txt.count("\n# ") + 1
    if "(continued)" in txt:
        bad += 1; print("TOO LONG, SPLIT:", f.name)
    if CHECK:
        for b in re.split(r"(?m)^(?=# )", txt)[1:]:
            n = len(tok.encode(b, add_special_tokens=False).ids)
            if n > 499:
                bad += 1
            print(f"{'TOO LONG' if n > 499 else 'ok':8} {n:4} tokens (limit 490) | {f.name} | {b.split(chr(10))[0][:110]}")
    else:
        (out / folder / f"{count[label]:02d} {short} {suffix}.md").write_text(txt, encoding="utf-8")
print(count, nl, "lines,", blocks, "blocks,", bad, "to check; largest block", big)
