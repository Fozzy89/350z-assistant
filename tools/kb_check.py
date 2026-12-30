"""Check every knowledge file: blocks, headings, sizes.

Usage (run with -I): python -I kb_check.py <knowledge dir> [--over N] [--show K]

Reports files that do not start with a '# ' heading, blocks whose estimated size is over
N tokens (default 430; the search tool cuts at 500), and totals per top-level folder.
"""
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kblib  # noqa: E402


def blocks_of(text: str):
    parts = re.split(r"(?m)^# ", text)
    if parts and not parts[0].strip():
        parts = parts[1:]
    for part in parts:
        head, _, body = part.partition("\n")
        yield head.strip(), body.strip()


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    root = Path(sys.argv[1])
    over = int(sys.argv[sys.argv.index("--over") + 1]) if "--over" in sys.argv else 430
    show = int(sys.argv[sys.argv.index("--show") + 1]) if "--show" in sys.argv else 40
    per = collections.defaultdict(lambda: [0, 0, 0, 0])   # files, blocks, chars, oversize
    bad_start, big, no_ref = [], [], []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        top = path.relative_to(root).parts[0]
        if path.suffix.lower() not in (".md", ".txt"):
            per[top + " (other files)"][0] += 1
            continue
        text = path.read_text(encoding="utf-8")
        stat = per[top]
        stat[0] += 1
        stat[2] += len(text)
        if not text.startswith("# "):
            bad_start.append(str(path.relative_to(root)))
        for head, body in blocks_of(text):
            stat[1] += 1
            size = kblib.est_tokens(head) + kblib.est_tokens(body)
            if not head.startswith("["):
                no_ref.append((str(path.relative_to(root)), head[:90]))
            if size > over:
                stat[3] += 1
                longest = max(body.split("\n"), key=kblib.est_tokens, default="")
                big.append((size, str(path.relative_to(root)), head[:110], kblib.est_tokens(longest), longest[:160]))
    print(f"{'folder':<34}{'files':>7}{'blocks':>8}{'chars':>12}{'over ' + str(over):>10}")
    for top, (f, b, c, o) in sorted(per.items()):
        print(f"{top:<34}{f:>7}{b:>8}{c:>12,}{o:>10}")
    print(f"files not starting with a heading: {len(bad_start)} {bad_start[:10]}")
    print(f"blocks whose heading has no [reference]: {len(no_ref)}")
    for item in no_ref[:10]:
        print("   ", item)
    big.sort(reverse=True)
    print(f"blocks over {over} estimated tokens: {len(big)}")
    for size, path, head, lsize, longest in big[:show]:
        print(f"  ~{size} {path}\n      {head}\n      longest line ~{lsize}: {longest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
