"""Convert the NHTSA material (service bulletins, recall, investigation, complaints) to knowledge files.

Usage (run with -I, the PDFs are downloaded data):
    python -I build_bulletins.py <bulletin index json> <pdf dir> <vehicle details json> <out dir>

Writes one file per bulletin plus an index, a recalls/investigations file and a
complaints file into <out dir>. Every file is a run of small blocks, each headed by
the document and page it comes from (see kblib.py).
"""
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pymupdf  # noqa: E402

import doclib  # noqa: E402
import kblib  # noqa: E402

VEHICLE = "2007 Nissan 350Z (Z33, VQ35HR)"


def safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("_")


def listed(val) -> str:
    if isinstance(val, list):
        return ", ".join(str(c.get("name", c)) if isinstance(c, dict) else str(c) for c in val)
    return " ".join(str(val).split())


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    pymupdf.TOOLS.mupdf_display_errors(False)
    index_path, pdf_dir, details_path, out = map(Path, sys.argv[1:5])
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.md"):
        old.unlink()
    index = json.loads(index_path.read_text(encoding="utf-8"))
    index.sort(key=lambda b: (b["date"], b["bulletin"]))

    rows, ocr_pages, total_pages, n_blocks = [], 0, 0, 0
    used_names = collections.Counter()
    for b in index:
        number = b["bulletin"] or f"NHTSA-{b['nhtsa_id']}"
        base = safe(number)
        used_names[base] += 1
        if used_names[base] > 1:
            base = f"{base}_{b['nhtsa_id']}"
        summary = " ".join((b.get("summary") or "").split())
        first_line = (b.get("summary") or "").strip().splitlines()[0].strip() if b.get("summary") else ""
        title = first_line[:110] if first_line else number
        short = title[:70].rstrip()
        blocks = kblib.Blocks()
        blocks.start(f"[Nissan bulletin {number}] {title} — summary and details")
        blocks.add(f"Nissan service bulletin {number}, dated {b['date']}. NHTSA lists it as applying to the "
                   f"{VEHICLE}; many bulletins also cover other Nissan models, so check the applied-vehicle "
                   "list in the bulletin itself.")
        blocks.add(f"Component area (NHTSA): {', '.join(c for c in b['components'] if c) or 'not stated'}. "
                   f"NHTSA record ID: {b['nhtsa_id']}. Source: NHTSA manufacturer communications"
                   + (f", file(s): {', '.join(f['file'] for f in b['files'])}." if b["files"] else
                      " (NHTSA holds only the summary for this older bulletin, no document)."))
        blocks.add("NHTSA summary: " + (summary or "(no summary on file)"))
        for f in b["files"]:
            path = pdf_dir / f["file"]
            try:
                doc = pymupdf.open(path)
            except Exception as exc:
                blocks.add(f"(could not open {f['file']}: {exc})")
                continue
            for i, page in enumerate(doc, 1):
                pieces, method = doclib.page_pieces(page)
                total_pages += 1
                ocr_pages += method == "ocr"
                note = " (text read by OCR from a scanned page — verify numbers against the PDF)" \
                    if method == "ocr" else ""
                head = f"[Nissan bulletin {number}, page {i} of {doc.page_count}] {short}{note}"
                cont = f"[Nissan bulletin {number}, page {i} of {doc.page_count}] (continued) {short}{note}"
                blocks.start(head)
                for kind, payload in pieces:
                    if kind == "table":
                        blocks.add_table(payload, cont)
                    else:
                        blocks.add(payload, cont)
            doc.close()
        (out / f"bulletin_{base}.md").write_text(blocks.render(), encoding="utf-8")
        n_blocks += blocks.stats()[0]
        rows.append([b["date"], number, ", ".join(c for c in b["components"] if c), title.replace("|", "/"),
                     "yes" if b["files"] else "summary only", f"bulletin_{base}.md"])

    idx = kblib.Blocks()
    idx.start(f"[Nissan bulletins index] Service bulletins for the {VEHICLE}")
    idx.add(f"{len(rows)} bulletins that NHTSA lists as applying to this vehicle, oldest first. "
            "Each has its own file in this folder.")
    idx.add_table([["Date", "Bulletin", "Area", "Subject", "Document", "File"]] + rows,
                  f"[Nissan bulletins index] Service bulletins for the {VEHICLE} (continued)")
    (out / "bulletins_index.md").write_text(idx.render(), encoding="utf-8")

    issues = json.loads(details_path.read_text(encoding="utf-8"))["results"][0]["safetyIssues"]
    rec = kblib.Blocks()
    rec.start(f"[NHTSA recalls and investigations] {VEHICLE} — overview")
    rec.add(f"Safety recalls and NHTSA investigations for the {VEHICLE}. Source: NHTSA (api.nhtsa.gov). "
            "Recall repairs are free at a Nissan dealer; check a specific car's open recalls by VIN at "
            "nhtsa.gov/recalls.")
    for r in issues.get("recalls") or []:
        camp = r.get("nhtsaCampaignNumber")
        head = f"[NHTSA recall {camp}] {r.get('subject') or ''} — {VEHICLE}".replace("]  —", "] —")
        rec.start(head)
        for key, label in (("reportReceivedDate", "Report received"), ("components", "Component"),
                           ("summary", "Summary"), ("consequence", "Consequence"),
                           ("correctiveAction", "Remedy"), ("notes", "Notes"),
                           ("potentialNumberOfUnitsAffected", "Units affected")):
            if r.get(key):
                rec.add(f"{label}: {listed(r[key])}", head.replace("] ", "] (continued) ", 1))
    for inv in issues.get("investigations") or []:
        head = f"[NHTSA investigation {inv.get('nhtsaActionNumber')}] {inv.get('subject') or ''} — {VEHICLE}"
        rec.start(head)
        for key, label in (("openDate", "Opened"), ("closeDate", "Closed"), ("summary", "Summary")):
            if inv.get(key):
                rec.add(f"{label}: {listed(inv[key])}", head.replace("] ", "] (continued) ", 1))
    (out / "recalls_and_investigations.md").write_text(rec.render(), encoding="utf-8")

    complaints = issues.get("complaints") or []
    by_comp = collections.Counter()
    items = []
    for c in sorted(complaints, key=lambda c: str(c.get("dateOfIncident") or c.get("dateFiled") or "")):
        comps = listed(c.get("components") or "UNKNOWN") or "UNKNOWN"
        for part in comps.split(","):
            by_comp[part.strip()] += 1
        desc = " ".join(str(c.get("description") or c.get("summary") or "").split())
        items.append((c.get("odiNumber") or c.get("nhtsaIdNumber") or "", comps,
                      str(c.get("dateOfIncident") or "")[:10] or "not given",
                      str(c.get("dateFiled") or c.get("dateComplaintFiled") or "")[:10] or "not given", desc))
    comp = kblib.Blocks()
    comp.start(f"[NHTSA owner complaints] {VEHICLE} — overview and counts")
    comp.add(f"{len(complaints)} complaints filed with NHTSA by owners of the {VEHICLE}. These are unverified "
             "owner reports, useful for seeing which failures owners actually report; they are not diagnoses.")
    comp.add("Count by component: " + "; ".join(f"{name}: {n}" for name, n in by_comp.most_common()) + ".")
    for odi, comps, incident, filed, desc in items:
        head = f"[NHTSA owner complaint {odi}] {comps} — {VEHICLE} (unverified owner report)"
        comp.start(head)
        comp.add(f"Incident date: {incident}; filed: {filed}. Component: {comps}.")
        comp.add("Owner's description: " + desc, head.replace("] ", "] (continued) ", 1))
    (out / "owner_complaints.md").write_text(comp.render(), encoding="utf-8")

    print(f"{len(rows)} bulletin files, {total_pages} pages converted ({ocr_pages} by OCR), {n_blocks} blocks")
    print(f"{len(issues.get('recalls') or [])} recalls, {len(issues.get('investigations') or [])} "
          f"investigations, {len(complaints)} complaints -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
