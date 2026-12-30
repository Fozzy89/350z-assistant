"""Build the searchable text version of the service manual from the extracted pages.

Usage (run with -I):
    python -I build_manual.py <build/fsm dir> <knowledge/manual dir>

Reads   pages/<SEC>.json            page models from fsm_extract.py
        ocr/figures.jsonl           text read from inside figures (optional)
        vision/<SEC>.json           checked torque tables per figure (optional)
Writes  one text file per manual topic, one contents file per section, and
        <build/fsm dir>/topics.json describing every file written.

Every file is a run of small blocks, each headed by its page reference and topic,
so that whatever piece the search hands to the model says where it came from
(see kblib.py for why).
"""
import collections
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fsmlib  # noqa: E402
import kblib  # noqa: E402
import matrixlib  # noqa: E402
import torque_lib  # noqa: E402

VEHICLE = "2007 Nissan 350Z (Z33, VQ35HR engine)"
SOURCE = "2007 350Z service manual"
SECTIONS = {
    "GI": "General Information", "EM": "Engine Mechanical", "LU": "Engine Lubrication System",
    "CO": "Engine Cooling System", "EC": "Engine Control System", "FL": "Fuel System",
    "EX": "Exhaust System", "ACC": "Accelerator Control System", "CL": "Clutch",
    "MT": "Manual Transmission", "AT": "Automatic Transmission", "PR": "Propeller Shaft",
    "RFD": "Rear Final Drive", "FAX": "Front Axle", "RAX": "Rear Axle", "FSU": "Front Suspension",
    "RSU": "Rear Suspension", "WT": "Road Wheels and Tires", "BR": "Brake System",
    "PB": "Parking Brake System", "BRC": "Brake Control System", "PS": "Power Steering System",
    "STC": "Steering Control System", "SB": "Seat Belts", "SRS": "Supplemental Restraint System (Airbags)",
    "BL": "Body, Lock and Security System", "GW": "Glass, Window System and Mirrors", "RF": "Roof",
    "EI": "Exterior and Interior", "IP": "Instrument Panel", "SE": "Seat",
    "ATC": "Automatic Air Conditioner", "SC": "Starting and Charging System", "LT": "Lighting System",
    "DI": "Driver Information System", "WW": "Wiper, Washer and Horn", "BCS": "Body Control System",
    "LAN": "LAN System (CAN communication)", "AV": "Audio, Visual and Navigation System",
    "ACS": "Auto Cruise Control System", "PG": "Power Supply, Ground and Circuit Elements",
    "MA": "Maintenance", "IDX": "Alphabetical Index", "FWD": "Foreword and Quick Reference Index",
}
SKIP_SECTIONS = {"IDX"}   # the alphabetical index only points at pages; it would crowd search results
WORD_RE = re.compile(r"[A-Za-z]+(?:-[A-Za-z]+)*")
SOFT_RE = re.compile(r"([A-Za-z]+)-\u00ad([A-Za-z]+)")
BARE_NUM_RE = re.compile(r"[^A-Za-z0-9]*\d{1,2}[^A-Za-z0-9]*")
WIRING_RE = re.compile(r"^T[A-Z]W[A-Z]")


def safe_name(text: str, limit: int = 70) -> str:
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f]', " ", text)
    text = re.sub(r"\s+", " ", text).strip(" .")
    return text[:limit].rstrip(" .")


STEP_RE = re.compile(r"^\d{1,2}\.\s*\S")
MERGED_RE = re.compile(r"^(\D.*?\S)\s+(1\.\s?[A-Z0-9].*)$")
SYSTEM_RE = re.compile(r"^\[[^\]]+\]$")


def refine_headings(elements: list) -> list:
    """Tell the manual's numbered diagnostic steps ("2. CHECK POWER SUPPLY CIRCUIT") and its page-top
    system tags ("[ABS]") apart from real sub-headings, undo headings that swallowed their first
    step, and re-join step titles that wrapped onto a second line."""
    out = []
    for el in elements:
        prev = out[-1] if out else None
        if (prev and prev["type"] == "step" and el["type"] == "p" and el.get("bold") and not el.get("marker")
                and not el.get("red") and len(prev["text"]) > 60 and el["text"].isupper()
                and prev["text"].isupper() and 0 < el["y"] - prev["y"] < 24):
            prev["text"] += " " + el["text"]
            continue
        if prev and el["type"] == "h3" == prev["type"] and 0 < el["y"] - prev["y"] < 13:   # heading wrapped onto a second line
            a, b = prev["text"].rstrip(), el["text"].strip()
            prev["text"] = f"{a}\u00ad{b}" if a.endswith("-") else f"{a} {b}"
            continue
        if el["type"] in ("h2", "h3"):
            text = el["text"].strip()
            merged = MERGED_RE.match(text)
            if SYSTEM_RE.match(text):
                out.append(dict(el, type="system"))
                continue
            if STEP_RE.match(text):
                out.append(dict(el, type="step"))
                continue
            if merged:
                out.append(dict(el, text=merged.group(1)))
                out.append(dict(el, type="step", text=merged.group(2)))
                continue
        out.append(el)
    return out


def element_texts(page: dict):
    for el in page["elements"]:
        if el["type"] in ("p", "h1", "h2", "h3", "step"):
            yield el["text"]
        elif el["type"] == "table":
            for row in el["rows"]:
                yield from row


def load_ocr(path: Path) -> dict:
    out = {}
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if "items" in rec:
                    out[(rec["section"], rec["xref"])] = rec
    return out


TORQUES: dict = {}      # results of the slow figure-torque search, kept between builds in <build>/torque_cache.json


def cached_torques(items: list) -> list:
    key = hashlib.sha1(json.dumps(items, sort_keys=True).encode()).hexdigest()
    if key not in TORQUES:
        TORQUES[key] = [t for t in torque_lib.find_torques(items) if "nm" in t]
    return TORQUES[key]


MARKS: dict = {}     # {page: [(x, y, part name)]}: parts that carry the "always replace" symbol in the drawings


def load_marks(build: Path) -> None:
    pos, named = build / "marks_pos.json", build / "marks_named.json"
    if not (pos.exists() and named.exists()):
        return
    P = json.loads(pos.read_text(encoding="utf-8"))
    for page, parts in json.loads(named.read_text(encoding="utf-8")).items():
        MARKS[page] = [(P[page][int(n) - 1][0], P[page][int(n) - 1][1], part.strip().rstrip("."))
                       for n, part in parts.items()
                       if not part.upper().startswith(("LEGEND", "NOT A MARK", "UNCLEAR"))]


def only_part(n: str) -> str:
    """"Gasket (9), throttle body" was read as "replace the throttle body": say that only the gasket is meant."""
    return re.sub(r"^(gasket)( \(\d+\))?, (.+)$", r"\1\2 of: \3 (only the \1, not the part it seals)", n, flags=re.I)


def with_marks(parts: list, el: dict, page: str) -> list:
    """Put the full list of always-replace parts of this figure into its text."""
    x0, y0, x1, y1 = el.get("bbox") or (0, 0, 0, 0)
    names = list(dict.fromkeys(m[2] for m in MARKS.get(page, []) if x0 - 6 <= m[0] <= x1 + 6 and y0 - 6 <= m[1] <= y1 + 6))
    if not names:
        return parts
    line = "Marked in the figure as always replace after every disassembly: " + "; ".join(map(only_part, names)) + "."
    for i, part in enumerate(parts):
        if isinstance(part, str) and part.startswith("Marked in the figure as always replace"):
            return parts[:i] + [line] + parts[i + 1:]
    return parts + [line]


def figure_parts(el: dict, section: str, ocr: dict, vision: dict) -> list:
    """Text standing in for a figure: a list of paragraphs (str) and tables (list of rows)."""
    name = el["fig_id"] or f"image {el['xref']}"
    rec = ocr.get((section, el["xref"]))
    labels = list(el.get("labels") or [])
    checked = vision.get(str(el["xref"])) or (vision.get(el["fig_id"]) if el["fig_id"] else None)
    if checked:
        out = [f"[Figure {name}: {checked.get('title') or checked.get('kind', 'component diagram')}. "
               "Tightening torques printed in this figure, matched to the fasteners they belong to:]"]
        rows = [["Fastener / part", "Tightening torque", "Notes"]]
        # "(3)" is a number in the picture; Gemma read it as "3 bolts". Straight after bolt/nut/screw it can be a real count, so that stays.
        rows += [[re.sub(r"(?<!bolt)(?<!bolts)(?<!nut)(?<!nuts)(?<!screw)(?<!screws) \((\d{1,2})\)", r" (no. \1 in the picture)", r["part"]), r["torque"], r.get("notes", "")] for r in checked["rows"]]
        out.append(rows)
        if checked.get("replace"):
            out.append("Marked in the figure as always replace after every disassembly: "
                       + "; ".join(map(only_part, checked["replace"])) + ".")
        if checked.get("notes"):
            out.append(checked["notes"])
        return out
    wiring = bool(WIRING_RE.match(name))
    if not rec:
        extra = f" Labels: {'; '.join(labels)}." if labels else ""
        return [f"[Figure {name}.{extra}]"]
    torques = cached_torques(rec["items"])
    words, positions = [], 0
    for it in sorted(rec["items"], key=lambda i: (round(i["y"] / 40), i["x"])):
        txt = " ".join(it["t"].split())
        if it["s"] < 0.6 or len(txt) < 2 or txt == el["fig_id"]:
            continue
        if not wiring and BARE_NUM_RE.fullmatch(txt):
            positions += 1      # bolt-order numbers and callouts: in reading order they would look like a sequence
            continue
        if txt not in words:
            words.append(txt)
    kind = "Wiring diagram" if wiring else "Figure"
    out = []
    lead = f"[{kind} {name}."
    if torques:
        lead += (" Tightening torques printed in this figure (the figure shows which fastener each "
                 "belongs to): " + "; ".join(torque_lib.fmt(t) for t in torques) + ".")
    if positions >= 4:
        lead += " Numbered positions (such as a bolt order) are marked in the picture itself; look at this manual page for them."
    shown = (labels + words)[:260]
    if not shown:
        return [lead + "]"]
    intro = " Text read from the wiring diagram (labels only, connections are in the drawing): " if wiring \
        else " Text in the figure: "
    for i in range(0, len(shown), 45):
        chunk = "; ".join(shown[i:i + 45])
        if i == 0:
            out.append(lead + intro + chunk + (".]" if len(shown) <= 45 else ";"))
        else:
            out.append(f"[{kind} {name}, text continued: " + chunk + (".]" if i + 45 >= len(shown) else ";"))
    return out


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    build, out = Path(sys.argv[1]), Path(sys.argv[2])
    load_marks(build)
    ocr = load_ocr(build / "ocr" / "figures.jsonl")
    stamp = hashlib.sha1(Path(torque_lib.__file__).read_bytes()).hexdigest()
    cache_path = build / "torque_cache.json"
    if cache_path.exists():
        saved = json.loads(cache_path.read_text(encoding="utf-8"))
        if saved["stamp"] == stamp:
            TORQUES.update(saved["torques"])
    n_cached = len(TORQUES)
    sections = {}
    for path in sorted((build / "pages").glob("*.json")):
        sections[path.stem] = json.loads(path.read_text(encoding="utf-8"))
        for page in sections[path.stem]:
            page["elements"] = refine_headings(page["elements"])

    # vocabulary for undoing line-break hyphenation
    vocab = collections.Counter()
    for pages in sections.values():
        for page in pages:
            for text in element_texts(page):
                for word in WORD_RE.findall(text.replace("-\u00ad", "\u00ad")):
                    vocab[word.lower()] += 1

    def resolve(text: str) -> str:
        def pick(m: re.Match) -> str:
            a, b = m.group(1), m.group(2)
            joined, hyph = (a + b).lower(), f"{a}-{b}".lower()
            if vocab[hyph] > vocab[joined]:
                return f"{a}-{b}"
            return a + b
        text = text.replace("GI⁻⁴⁵", "GI-45").replace("Prod⁻", "Prod-")
        text = SOFT_RE.sub(pick, text).replace("\u00ad", "")
        text = re.sub(r"\bm ?L(?=\s*\()", "mL", text)                              # the litre sign is a separate picture
        text = re.sub(r"\blmp\b", "Imp", text)                                   # "lmp qt" (letter l) in the original
        return re.sub(r"\b([A-Z]{2,3})- ?(\d{1,3})\b", r"\1-\2", text)

    if out.exists():
        shutil.rmtree(out)
    manifest, stats = [], collections.Counter()
    biggest = (0, "")
    for sec, pages in sections.items():
        if sec in SKIP_SECTIONS:
            stats["index_pages"] += len(pages)
            continue
        sec_name = SECTIONS.get(sec, sec)
        vis_path = build / "vision" / f"{sec}.json"
        vision = json.loads(vis_path.read_text(encoding="utf-8")) if vis_path.exists() else {}
        sec_dir = out / safe_name(f"{sec} {sec_name}")
        sec_dir.mkdir(parents=True, exist_ok=True)
        revision = next((p["revision"] for p in pages if p.get("revision")), "")

        # ---- group pages into topics -------------------------------------------------
        # entry = (kind, payload, pdf page); a topic is a list of entries
        topics: list[dict] = []
        current = None
        labels = {}

        def new_topic(title: str, pfp: str = "", front: bool = False) -> dict:
            topic = {"title": title, "pfp": pfp, "front": front, "entries": []}
            topics.append(topic)
            return topic

        for page in pages:
            pno = page["pdf_page"]
            labels[pno] = page["label"] or f"{sec} p.{pno}"
            has_h1 = any(e["type"] == "h1" for e in page["elements"])
            run = page["running"]
            if not has_h1:
                if current is None:
                    plain = sec == "FWD"
                    current = new_topic(sec_name if plain else "Contents", front=not plain)
                elif run and (current["front"] or run.upper() != current["title"].upper()):
                    current = new_topic(run)
            for el in page["elements"]:
                kind = el["type"]
                if kind == "h1":
                    current = new_topic(resolve(el["text"]), el.get("pfp", ""))
                    continue
                if current is None:
                    current = new_topic(run or sec_name)
                if kind in ("h2", "h3", "step", "system"):
                    current["entries"].append((kind, resolve(el["text"]), pno))
                elif kind == "p":
                    text = resolve(el["text"])
                    if el.get("red") or (el.get("bold") and not el.get("marker")):
                        text = f"**{text}**"
                    current["entries"].append(("p", "  " * el.get("indent", 0) + text, pno))
                elif kind == "table":
                    rows = [[resolve(c) for c in row] for row in el["rows"]]
                    prose = matrixlib.as_text(rows)
                    if prose:
                        current["entries"] += [("p", line, pno) for line in prose]
                        stats["charts_as_text"] += 1
                    else:
                        current["entries"].append(("table", rows, pno))
                    stats["tables"] += 1
                elif kind == "figure":
                    for part in with_marks(figure_parts(el, sec, ocr, vision), el, f"{sec}-{pno}"):
                        current["entries"].append(("table" if isinstance(part, list) else "fig", part, pno))
                    stats["figures"] += 1
            if current is not None and not any(e[2] == pno for e in current["entries"]):
                current["entries"].append(("p", "", pno))  # keeps empty pages accounted for

        if not any(not t["front"] for t in topics):
            for t in topics:
                t["front"] = False  # a section with no topic headings: keep everything
        covered = {e[2] for t in topics for e in t["entries"]}
        missing_pages = [p["pdf_page"] for p in pages if p["pdf_page"] not in covered]
        if missing_pages:
            print(f"  WARNING {sec}: pages in no topic: {missing_pages}")

        # ---- write files; long topics are split at sub-headings --------------------------
        listing = []
        for topic in topics:
            if not topic["entries"]:
                continue
            if topic["front"]:
                stats["contents_pages"] += len({e[2] for e in topic["entries"]})
                continue

            def size(entry) -> int:
                return sum(len(c) for row in entry[1] for c in row) if entry[0] == "table" else len(entry[1])

            parts, cur, cur_len = [], [], 0
            for entry in topic["entries"]:
                page_break = bool(cur) and entry[2] != cur[-1][2]
                if cur and ((entry[0] == "h2" and cur_len > 9000) or (entry[0] == "step" and cur_len > 20000) or (page_break and cur_len > 26000)):
                    parts.append(cur)
                    cur, cur_len = [], 0
                cur.append(entry)
                cur_len += size(entry)
            if cur:
                parts.append(cur)
            t_title = topic["title"].strip()
            state = {"h2": "", "h3": "", "h4": "", "step": "", "system": "", "page": None}
            for index, part in enumerate(parts):
                first_pdf, last_pdf = part[0][2], part[-1][2]
                first_label, last_label = labels[first_pdf], labels[last_pdf]
                span = first_label if first_pdf == last_pdf else f"{first_label} to {last_label}"
                pdf_span = f"page {first_pdf}" if first_pdf == last_pdf else f"pages {first_pdf}–{last_pdf}"
                sub = next((e[1] for e in part if e[0] == "h2"), state["h2"]) if len(parts) > 1 else ""
                title = t_title + (f" — {sub}" if sub else "")
                nice = t_title.title() if t_title.isupper() else t_title
                fname = safe_name(f"{sec}-{first_pdf:03d} {nice}" + (f" - {sub}" if sub else ""), 90) + ".md"
                n = 2
                while (sec_dir / fname).exists():
                    fname = safe_name(f"{sec}-{first_pdf:03d} {nice}" + (f" - {sub}" if sub else ""), 84) + f" ({n}).md"
                    n += 1

                blocks = kblib.Blocks()
                state["page"] = None

                def heading(pno: int, cont: bool = False) -> str:
                    chain = " › ".join(x for x in (
                        f"{t_title} {state['system']}".strip(), state["h2"], state["h3"], state["h4"], state["step"]) if x)
                    return f"[{labels[pno]}] {chain}" + (" (continued)" if cont else "") \
                        + f" — {SOURCE}, {sec_name}"

                outline = []
                for kind, payload, pno in part:
                    new_page = pno != state["page"]
                    state["page"] = pno
                    if kind == "system":
                        changed, state["system"] = state["system"] != payload, payload
                        if new_page or changed:
                            blocks.start(heading(pno, cont=bool(state["step"] or state["h2"])))
                        continue
                    if kind == "h2":
                        state["h2"], state["h3"], state["h4"], state["step"] = payload, "", "", ""
                        outline.append(f"{payload} ({labels[pno]})")
                        blocks.start(heading(pno))
                        continue
                    if kind == "h3":
                        first_word = re.search(r"[A-Za-z]{2,}", payload)
                        if state["h3"] and first_word and not first_word.group().isupper():
                            state["h4"], state["step"] = payload, ""    # mixed case = one level below the capitals
                        else:
                            state["h3"], state["h4"], state["step"] = payload, "", ""
                        if new_page or blocks.size() >= 110 or blocks.size() == 0:
                            blocks.start(heading(pno))
                        else:
                            blocks.add(f"**{payload}**", heading(pno))
                        continue
                    if kind == "step":
                        state["step"] = payload
                        blocks.start(heading(pno))
                        continue
                    if new_page:
                        blocks.start(heading(pno, cont=bool(blocks.blocks) or blocks.size() > 0))
                    if kind == "table":
                        blocks.add_table(payload, heading(pno, cont=True))
                    elif payload:
                        blocks.add(payload, heading(pno, cont=True))
                n_blocks, max_block = blocks.stats()
                if max_block > biggest[0]:
                    biggest = (max_block, f"{sec_dir.name}/{fname}")
                stats["blocks"] += n_blocks
                stats["oversize_blocks"] += sum(
                    1 for h, b in blocks.blocks if kblib.est_tokens(h) + kblib.est_tokens("\n".join(b)) > 430)
                overview = (f"# [{span}] {title} — {SOURCE}, {sec_name} — overview of this file\n\n"
                            f"{VEHICLE} factory service manual, section {sec} ({sec_name}), {span} "
                            f"({sec}.pdf {pdf_span})"
                            + (f", parts group {topic['pfp']}" if topic["pfp"] else "")
                            + (f", {revision}" if revision else "")
                            + (f". Part {index + 1} of {len(parts)} of the topic “{t_title}”" if len(parts) > 1 else "")
                            + ".\n")
                if outline:
                    shown, room = [], 260
                    for item in outline:
                        room -= kblib.est_tokens(item) + 1
                        if room < 0:
                            break
                        shown.append(item)
                    more = len(outline) - len(shown)
                    overview += ("\nIn this file: " + "; ".join(shown)
                                 + (f"; and {more} more sub-topics" if more else "") + ".\n")
                body = blocks.render()
                (sec_dir / fname).write_text(overview + "\n" + body, encoding="utf-8")
                stats["files"] += 1
                listing.append([title, span, topic["pfp"], fname])
                manifest.append({"section": sec, "title": title, "file": f"{sec_dir.name}/{fname}",
                                 "first_page": first_label, "last_page": last_label,
                                 "pdf_pages": [first_pdf, last_pdf], "pfp": topic["pfp"],
                                 "figures": sum(1 for e in part if e[0] == "fig"), "chars": len(body),
                                 "blocks": n_blocks})
        if listing:
            contents = kblib.Blocks()
            contents.start(f"[{sec}] Contents of section {sec} ({sec_name}) — {SOURCE}")
            contents.add(f"{VEHICLE} factory service manual, section {sec}: {sec_name}. "
                         "Each topic below has its own file in this folder; page numbers are the manual's own.")
            contents.add_table([["Topic", "Pages", "Parts group", "File"]] + listing,
                               f"[{sec}] Contents of section {sec} ({sec_name}) (continued) — {SOURCE}")
            (sec_dir / f"{sec}-000 Contents of section {sec}.md").write_text(contents.render(), encoding="utf-8")
            stats["files"] += 1

    if len(TORQUES) != n_cached:
        cache_path.write_text(json.dumps({"stamp": stamp, "torques": TORQUES}), encoding="utf-8")
    (build / "topics.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    sizes = sorted(m["chars"] for m in manifest)
    print(f"{stats['files']} files in {len(sections) - len(SKIP_SECTIONS)} section folders; {len(manifest)} topic files; "
          f"{stats['blocks']} blocks; {stats['tables']} tables; {stats['charts_as_text']} charts written as text; {stats['figures']} figure notes; "
          f"{stats['contents_pages']} contents pages and {stats['index_pages']} index pages left out; "
          f"OCR available for {len(ocr)} figures")
    print(f"blocks estimated over 430 tokens: {stats['oversize_blocks']}; largest block ~{biggest[0]} tokens in {biggest[1]}")
    if sizes:
        print(f"file size (chars): median {sizes[len(sizes) // 2]:,}, max {sizes[-1]:,}, total {sum(sizes):,}")
    per_sec = collections.Counter(m["section"] for m in manifest)
    print("files per section:", dict(per_sec.most_common()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
