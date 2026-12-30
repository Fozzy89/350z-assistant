"""Filter NHTSA manufacturer-communication flat files down to one vehicle.

Usage (run with -I, the zips are downloaded data):
    python -I nhtsa_filter.py <dir with TSBS_RECEIVED_*.zip> <output json> [model_year]

Reads the zip members in place (nothing is extracted to disk), keeps rows whose
Make is NISSAN, Model mentions 350Z and Model Year matches, and writes one
record per NHTSA ID with its components and products merged.
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

FIELDS = [
    "nhtsa_id", "replacement_bulletin", "date_added", "document_id",
    "communication_date", "campaign_id", "communication_type", "make",
    "model", "model_year", "nhtsa_components", "mfr_system",
    "mfr_subsystem", "summary",
]
MODEL_RE = re.compile(r"\b350\s*Z", re.IGNORECASE)


def decode(raw: bytes) -> str:
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace")


def main() -> int:
    src = Path(sys.argv[1])
    out = Path(sys.argv[2])
    year = sys.argv[3] if len(sys.argv) > 3 else "2007"

    docs: dict[str, dict] = {}
    for zpath in sorted(src.glob("TSBS_RECEIVED_*.zip")):
        with zipfile.ZipFile(zpath) as zf:
            for info in zf.infolist():
                if info.is_dir():
                    continue
                rows = kept = bad = 0
                with zf.open(info) as fh:
                    for raw in io.BufferedReader(fh):
                        rows += 1
                        parts = decode(raw).rstrip("\r\n").split("\t")
                        if len(parts) != len(FIELDS):
                            bad += 1
                            continue
                        rec = dict(zip(FIELDS, (p.strip().strip('"') for p in parts)))
                        if rec["make"].upper() != "NISSAN":
                            continue
                        if not MODEL_RE.search(rec["model"]):
                            continue
                        if rec["model_year"] != year:
                            continue
                        kept += 1
                        doc = docs.setdefault(rec["nhtsa_id"], {
                            **{k: rec[k] for k in (
                                "nhtsa_id", "document_id", "communication_date",
                                "date_added", "communication_type", "campaign_id",
                                "replacement_bulletin", "summary")},
                            "models": [], "nhtsa_components": [],
                            "mfr_systems": [], "mfr_subsystems": [],
                            "source_file": f"{zpath.name}:{info.filename}",
                        })
                        for key, val in (("models", rec["model"]),
                                         ("nhtsa_components", rec["nhtsa_components"]),
                                         ("mfr_systems", rec["mfr_system"]),
                                         ("mfr_subsystems", rec["mfr_subsystem"])):
                            if val and val not in doc[key]:
                                doc[key].append(val)
                        if len(rec["summary"]) > len(doc["summary"]):
                            doc["summary"] = rec["summary"]
                print(f"{zpath.name} / {info.filename}: {rows} rows, "
                      f"{kept} matching, {bad} with unexpected field count")

    ordered = sorted(docs.values(), key=lambda d: (d["communication_date"], d["nhtsa_id"]))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(ordered, indent=1, ensure_ascii=False), encoding="utf-8")

    by_year: dict[str, int] = {}
    for d in ordered:
        by_year[d["communication_date"][:4]] = by_year.get(d["communication_date"][:4], 0) + 1
    print(f"\n{len(ordered)} distinct communications for {year} NISSAN 350Z -> {out}")
    print("by communication year:", dict(sorted(by_year.items())))
    print("types:", sorted({d["communication_type"] for d in ordered}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
