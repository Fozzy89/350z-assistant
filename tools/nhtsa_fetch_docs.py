"""Download the bulletin documents NHTSA lists for one vehicle.

Usage (run with -I):
    python -I nhtsa_fetch_docs.py <vehicle_details.json> <records dir> <pdf dir> <index json>

For every manufacturer communication in the vehicle detail record it fetches the
per-bulletin record from api.nhtsa.gov, then each attached document from
static.nhtsa.gov. Only those two hosts are contacted. Existing files are kept.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

API_HOST = "api.nhtsa.gov"
DOC_HOST = "static.nhtsa.gov"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; manual-indexer)", "Accept": "*/*"}
SAFE_NAME = re.compile(r"[^A-Za-z0-9._-]")


def get(url: str, expect_host: str, timeout: int = 120) -> bytes:
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "https" or parsed.hostname != expect_host:
        raise ValueError(f"refusing unexpected URL: {url}")
    req = urllib.request.Request(url, headers=HEADERS)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as exc:  # network hiccup: back off and retry
            if attempt == 3:
                raise
            print(f"   retry {attempt + 1} after error: {exc}")
            time.sleep(3 * (attempt + 1))
    raise RuntimeError("unreachable")


def main() -> int:
    details_path, rec_dir, pdf_dir, index_path = map(Path, sys.argv[1:5])
    rec_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)

    details = json.loads(details_path.read_text(encoding="utf-8"))
    comms = details["results"][0]["safetyIssues"]["manufacturerCommunications"]
    index, total_bytes, failures = [], 0, []

    for n, comm in enumerate(comms, 1):
        nid = int(comm["nhtsaIdNumber"])
        number = comm.get("manufacturerCommunicationNumber") or ""
        rec_path = rec_dir / f"{nid}.json"
        try:
            if not rec_path.exists():
                url = (f"https://{API_HOST}/safetyIssues/byNhtsaId?nhtsaId={nid}"
                       "&filter=issueType&filterValue=manufacturerCommunications")
                rec_path.write_bytes(get(url, API_HOST))
                time.sleep(0.4)
            rec = json.loads(rec_path.read_text(encoding="utf-8"))
            mc = rec["results"][0]["manufacturerCommunications"][0]
        except Exception as exc:
            failures.append(f"{nid} {number}: record: {exc}")
            continue

        files = []
        for doc in mc.get("associatedDocuments") or []:
            name = SAFE_NAME.sub("_", Path(str(doc.get("fileName") or "")).name)
            url = str(doc.get("url") or "")
            if not name or not url:
                continue
            target = pdf_dir / name
            try:
                if not target.exists() or target.stat().st_size == 0:
                    target.write_bytes(get(url, DOC_HOST))
                    time.sleep(0.4)
                size = target.stat().st_size
                with target.open("rb") as fh:
                    is_pdf = fh.read(5) == b"%PDF-"
                total_bytes += size
                files.append({"file": name, "bytes": size, "is_pdf": is_pdf,
                              "kind": doc.get("summary"), "url": url})
            except Exception as exc:
                failures.append(f"{nid} {number}: {name}: {exc}")

        index.append({
            "bulletin": number, "nhtsa_id": nid,
            "date": (mc.get("communicationDate") or "")[:10],
            "components": [c.get("name") for c in mc.get("components") or []],
            "summary": mc.get("summary") or "",
            "files": files,
        })
        print(f"[{n:>2}/{len(comms)}] {number or nid}: {len(files)} file(s)")

    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(json.dumps(index, indent=1, ensure_ascii=False), encoding="utf-8")
    n_files = sum(len(i["files"]) for i in index)
    not_pdf = [f["file"] for i in index for f in i["files"] if not f["is_pdf"]]
    print(f"\n{len(index)} bulletins, {n_files} files, {total_bytes / 1048576:.1f} MB -> {pdf_dir}")
    print(f"files that are not PDFs: {not_pdf or 'none'}")
    print(f"failures: {failures or 'none'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
