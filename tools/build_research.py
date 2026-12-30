"""Part-number sheet and known-issues sheet from the web research, with source and confidence on every entry.
Usage: python -I build_research.py <build/research> <knowledge/quick-reference>"""
import json, re, sys
from pathlib import Path
from urllib.parse import urlparse
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib
src, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.stdout.reconfigure(encoding="utf-8")
LABEL = {"manual": "from the Nissan owner's manual", "verified": "CONFIRMED on two or more parts catalogs", "single-source": "SEEN IN ONE CATALOG ONLY, confirm by VIN before ordering",
         "conflict": "SOURCES DISAGREE, confirm by VIN before ordering"}
FIX = json.loads((src / "part_overrides.json").read_text(encoding="utf-8")) if (src / "part_overrides.json").exists() else {}


def sentences(t, limit):
    out_, n = [], 0
    for s in re.split(r"(?<=[.;])\s+", re.sub(r"\s+", " ", t).strip()):
        if n + len(s) > limit and out_:
            break
        out_.append(s); n += len(s) + 1
    return " ".join(out_).rstrip(";")


def tidy(o):
    if isinstance(o, list):
        return [tidy(x) for x in o]
    if isinstance(o, dict):
        return {k: (v if k == "sources" else tidy(v)) for k, v in o.items()}
    if not isinstance(o, str):
        return o
    for a, b in ((r",? ?\(?in the local conversion\)?", ""), (r" - confirm against the coordinator's manual conversion", ""), (r"\(converted page (LU-7), not a web source\)", r"(\1)"),
                 (r"[Tt]he local (?:converted )?(?:2007 |factory )?manual", "the factory service manual"), (r"LOCAL FACTORY MANUAL", "FACTORY SERVICE MANUAL"),
                 (r"local factory manual", "factory service manual"), (r"CONFIRMED LOCALLY", "CONFIRMED"), (r"LOCAL EVIDENCE ONLY \(no web page was read for this\)", "EVIDENCE"),
                 (r"[Ll]ocal bulletin PDF", "Nissan bulletin"), (r"\(local PDF\) ?", ""), (r"the local (Nissan |2007 350Z |2007 )?(bulletin )?(list|file)", r"the bulletin list used here"),
                 (r"the local NHTSA file", "the NHTSA data"), (r"[Ll]ocal bulletin (?=NTB|file)", "Nissan bulletin "), (r"read locally", "read"), (r"is my reading of", "is inferred from")):
        o = re.sub(a, b, o)
    return o


def sites(urls):
    return ", ".join(dict.fromkeys(urlparse(u).netloc.replace("www.", "") for u in urls))


parts = tidy(json.loads((src / "part_numbers.json").read_text(encoding="utf-8")))
B = kblib.Blocks()
B.start("[parts list] Genuine Nissan part numbers for the 2007 350Z (VQ35HR) — how to use")
B.add("From public parts catalogs on the web in December 2026, not from the factory service manual. Each entry says how sure the number is. "
      "Nissan replaces numbers over time: always give the dealer or shop the car's VIN before buying. Parts for the 2003-2006 engine (VQ35DE) often do not fit.")
for p in parts:
    key = f"{p['part']}|{p['oem_number']}"
    if key in FIX:
        p = {**p, **FIX[key]}
        if p.get("drop"):
            continue
    head = f"[parts list] Part number: {p['part']} — {p['category']} — 2007 350Z VQ35HR"
    B.start(head)
    t = f"{p['part']}: **{p['oem_number']}**. Status: {LABEL[p['status']]}."
    if p.get("qty_per_car"):
        t += f" Quantity on the car: {p['qty_per_car']}."
    t += f" Fits: {p['applies_to']}."
    B.add(t, head + " (continued)")
    if p["supersedes"]:
        B.add("Replaces older numbers: " + ", ".join(p["supersedes"][:8]) + ".", head + " (continued)")
    if p["notes"]:
        B.add("Notes: " + sentences(p["notes"], 420), head + " (continued)")
    B.add("Source sites: " + sites(p["sources"]) + ".", head + " (continued)")
out.mkdir(parents=True, exist_ok=True)
nf = kblib.write_items(B.render(), out / "Part numbers", lambda h: "00 How to use" if "how to use" in h else re.sub(r"^\[parts list\] (Part number: )?", "", h).split(" — ")[0])
(out / "Part numbers.md").unlink(missing_ok=True)
print(nf, "part files")
print("parts", len(parts), "blocks/max", B.stats())

K = tidy(json.loads((src / "known_issues.json").read_text(encoding="utf-8")))
CONF = {"well-documented": "well documented (several independent sources)", "single-source": "limited evidence (one main source)",
        "anecdotal": "owner reports only"}
B = kblib.Blocks()
B.start("[known issues] Known problems of the 2007-2008 350Z (VQ35HR) — how to use")
B.add("Collected from recalls, Nissan bulletins, NHTSA complaints and owner forums, not from the factory service manual. Each entry says how strong the "
      "evidence is. A known issue is a place to look first, not a diagnosis: confirm with the check given before buying parts. Torques and limits come from the manual pages named.")
for x in K["issues"]:
    head = f"[known issues] {x['title']} — 2007 350Z known problem"
    cont = head + " (continued)"
    B.start(head)
    B.add(f"Applies to: {sentences(x['applies_to'], 260).rstrip('.')}. Evidence: {CONF.get(x['confidence'], x['confidence'])}"
          + ("; partly inferred from other model years." if x["inferred_from_other_models"] else "."), cont)
    B.add("Symptoms: " + "; ".join(x["symptoms"]) + ".", cont)
    if x["trouble_codes"]:
        B.add("Trouble codes: " + ", ".join(x["trouble_codes"]) + ".", cont)
    for lab, k in (("Likely cause", "likely_cause"), ("How to confirm", "how_to_confirm"), ("Fix", "fix_summary")):
        for i, s in enumerate(re.findall(r".{1,600}(?:(?<=[.;])\s|$)", re.sub(r"\s+", " ", x[k]).strip())):
            B.add((f"{lab}: " if i == 0 else "") + s.strip(), cont)
    if x["official_bulletins"]:
        B.add("Nissan bulletins: " + ", ".join(x["official_bulletins"]) + ".", cont)
    if x["notes"]:
        B.add("Limits of the evidence: " + sentences(x["notes"], 650), cont)
    B.add("Source sites: " + (sites(x["sources"]) or "local NHTSA and bulletin files") + ".", cont)
for x in K["does_not_apply"]:
    head = f"[known issues] Does NOT apply to the 2007 350Z: {x['title']}"
    B.start(head)
    B.add("Common 350Z advice that is wrong for this car. " + x["why_not_hr"], head + " (continued)")
nf = kblib.write_items(B.render(), out / "Known issues", lambda h: "00 How to use" if "how to use" in h else re.sub(r"^\[known issues\] ", "", h).split(" — ")[0])
(out / "Known issues.md").unlink(missing_ok=True)
print(nf, "issue files")
print("issues", len(K["issues"]), "+", len(K["does_not_apply"]), "blocks/max", B.stats())
