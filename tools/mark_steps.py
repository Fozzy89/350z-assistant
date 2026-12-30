"""When a numbered procedure is cut between two passages: join the halves if they are on the same page and fit in one passage; otherwise say so in both,
so nobody stops at the cut. Run after finish_manual.py. Changes no printed text.
usage: mark_steps.py <knowledge>   Adds "(NOT THE END: ...)" / "(Steps 1 to 7 come before this ...)" lines."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import kblib
sys.stdout.reconfigure(encoding="utf-8")
STEP = re.compile(r"(?m)^(?:\*\*)?(\d{1,2})\. (?=\S)")
SUB = re.compile(r"(?m)^\s{0,8}([a-z])\. (?=\S)")
HEAD = re.compile(r"(# \[[^\]]+\]) (.*) › (\d{1,2})\. (.*?)( — 2007 350Z.*)$")
kb = Path(sys.argv[1]); heads = nexts = 0; LIMIT = 460; done = skipped = joined = 0; sample = []
for f in sorted((kb / "manual").rglob("*.md")):
    if "Contents of section" in f.name: continue
    B = re.split(r"(?m)^(?=# )", f.read_text(encoding="utf-8")); B = [b for b in B if b.strip()]
    j = 0
    while j < len(B) - 1:                                   # join halves of one procedure
        h1, _, t1 = B[j].partition("\n"); h2, _, t2 = B[j + 1].partition("\n")
        x, y = [int(v) for v in STEP.findall(t1)], STEP.search(t2)
        base = lambda h: h.split(" — 2007 350Z")[0].replace(" (continued)", "")
        if "(continued)" in h2 and base(h2).startswith(base(h1).split("]")[0] + "]") and x and y and int(y[1]) == x[-1] + 1:
            w = [l for l in t1.split("\n") if l.startswith("Everyday words:")]
            t = "\n".join(l for l in t1.rstrip().split("\n") if not l.startswith("Everyday words:")).rstrip() + "\n" + "\n".join(l for l in t2.strip().split("\n") if not (w and l.startswith("Everyday words:"))).rstrip()
            t = f"{h1}\n{t}\n" + (f"\n{w[0]}\n" if w else "") + "\n"
            if kblib.est_tokens(t) <= 430: B[j] = t; del B[j + 1]; joined += 1; continue
        j += 1
    j = 0; part = {}
    while j < len(B) - 1:                                   # steps printed as numbered headings (not the OK / NG "GO TO" kind)
        h1, _, t1 = B[j].partition("\n"); h2, _, t2 = B[j + 1].partition("\n")
        m1, m2 = HEAD.match(h1), HEAD.match(h2)
        if m1 and m2 and m1[2] == m2[2] and int(m2[3]) == int(m1[3]) + 1 and not re.search(r"GO TO|>>", t1 + t2):
            w = [l for l in t1.split("\n") if l.startswith("Everyday words:")]
            strip = lambda t: "\n".join(l for l in t.strip().split("\n") if not l.startswith("Everyday words:")).strip()
            first = strip(t1) if "\u200b" in t1 else f"**{m1[3]}. {m1[4]}**\u200b\n" + strip(t1)
            t = f"{m1[1]} {m1[2]}{m1[5]}\n\n{first}\n**{m2[3]}. {m2[4]}**\u200b\n{strip(t2)}\n" + (f"\n{w[0]}\n" if w else "") + "\n"
            if m1[1] == m2[1] and kblib.est_tokens(t) <= 430:
                B[j] = t.replace(f"{m1[1]} {m1[2]}{m1[5]}", f"{m1[1]} {m1[2]} › {m2[3]}. {m2[4]}{m1[5]}", 1); part[j] = 1; del B[j + 1]; heads += 1; continue
            B[j] = t1 = f"{h1}\n{t1.rstrip()}\n\n(NOT THE END: the next part is \"{m2[3]}. {m2[4]}\" on {m2[1][2:]}. Search for it before giving this procedure.)\n\n"; nexts += 1
        j += 1
    for j in range(len(B)):                                 # a joined passage takes the name of the whole procedure
        if "\u200b" in B[j]:
            h, _, t = B[j].partition("\n"); m = HEAD.match(h)
            if not m: print("??", f.name, h[:200]); continue
            B[j] = f"{m[1]} {m[2]}{m[5]}\n{t}".replace("\u200b", "")
    body = [b.partition("\n")[2] for b in B]; ref = [(re.match(r"# \[([^\]]+)\]", b) or [0, ""])[1] for b in B]
    tail, head = {}, {}
    for i in range(len(B) - 1):
        a = [int(x) for x in STEP.findall(body[i])]; n = STEP.search(body[i + 1]); s = SUB.search(body[i + 1])
        cont = "(continued)" in B[i + 1].split("\n", 1)[0]
        la = SUB.findall(body[i][list(STEP.finditer(body[i]))[-1].start():]) if a else SUB.findall(body[i])
        if s and s[1] != "a" and la and ord(s[1]) == ord(la[-1]) + 1 and (not n or s.start() < n.start()):
            tail[i], head[i + 1] = f"step {s[1]}", f"Steps up to {la[-1]}"
        elif n and int(n[1]) > 1 and a and int(n[1]) == a[-1] + 1:
            tail[i], head[i + 1] = f"step {n[1]}", ("Step 1 comes" if a[-1] == 1 else f"Steps 1 to {a[-1]} come")
        elif a and cont and not n and i + 2 < len(B):      # a table, figure or note sits between the steps
            m = STEP.search(body[i + 2])
            if m and int(m[1]) == a[-1] + 1: tail[i] = f"step {m[1]}"; ref_after = ref[i + 2]
    for i in range(len(B)):
        t = B[i].rstrip()
        if i in head:
            x = f"({head[i]}{'' if 'come' in head[i] else ' come'} before this, on [{ref[i - 1]}].)"
            h, _, r = t.partition("\n")
            if kblib.est_tokens(t) + kblib.est_tokens(x) <= LIMIT: t = f"{h}\n\n{x}\n{r}"
            else: skipped += 1
        if i in tail and "(NOT THE END: the next part" not in t:
            x = f"(NOT THE END: {tail[i]} and the rest are on [{ref[i + 1]}]. Search for them before giving this procedure.)"
            if kblib.est_tokens(t) + kblib.est_tokens(x) <= LIMIT: t += "\n\n" + x; done += 1; sample.append((ref[i], tail[i], ref[i + 1]))
            else: skipped += 1
        B[i] = t + "\n\n"
    f.write_text("".join(B).rstrip() + "\n", encoding="utf-8")
print("heading steps joined:", heads, "marked:", nexts, "| joined:", joined, "| procedures marked as cut:", done, "| no room:", skipped, "| examples", sample[::max(1, len(sample) // 8)][:9])
