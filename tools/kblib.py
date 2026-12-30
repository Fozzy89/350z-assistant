"""Write knowledge files shaped for Unsloth's document search.

Unsloth (studio/backend/core/rag) cuts every file into pieces of at most ~500 tokens of
the search model, splitting first at "\n# " headings and then packing whole sections
together again. A piece is all the model sees when it answers, and a text file has no
page numbers of its own. So every knowledge file is written as a run of small blocks,
each starting with a "# " heading that says where the text comes from (document, page,
topic), and each small enough that a piece is always one or more whole blocks.
"""
from __future__ import annotations

import functools
import re

BLOCK_BUDGET = 290       # estimated tokens of body per block (the real limit is 500 incl. heading)
DATA_RE = re.compile(r"\d\.\d|\d\s*[-–]\s*\d|^\s*[-+]?\d+\s*$")
FIG_ONLY = re.compile(r"(?:\[Figure [^\]]*\]\s*)+")
_TOK = re.compile(r"[A-Za-z]+|\d+|[^\sA-Za-z\d]")


@functools.lru_cache(maxsize=None)
def est_tokens(text: str) -> int:
    """Deliberately generous estimate of WordPiece tokens (bge-small is the default search model)."""
    n = 0
    for tok in _TOK.findall(text):
        if tok[0].isalpha():
            n += 1 if len(tok) <= 5 else 2 if len(tok) <= 9 else 3 if len(tok) <= 14 else 4
        elif tok[0].isdigit():
            n += 1 if len(tok) <= 2 else 2 if len(tok) <= 5 else 3
        else:
            n += 1
    return n


def split_long(text: str, budget: int) -> list[str]:
    """Cut an over-long paragraph into pieces of at most ~budget tokens, at the gentlest
    boundary that works: lines, then sentences / list separators, then words."""
    for pattern in (r"\n", r"(?<=[.;:])\s+", r"\s+"):
        units = [u for u in re.split(pattern, text) if u.strip()]
        if len(units) < 2:
            continue
        joiner = "\n" if pattern == r"\n" else " "
        out, cur, cost = [], [], 0
        for unit in units:
            c = est_tokens(unit)
            if c > budget * 1.25 and pattern != r"\s+":
                if cur:
                    out.append(joiner.join(cur))
                    cur, cost = [], 0
                out.extend(split_long(unit, budget))
                continue
            if cur and cost + c > budget:
                out.append(joiner.join(cur))
                cur, cost = [], 0
            cur.append(unit)
            cost += c
        if cur:
            out.append(joiner.join(cur))
        return out
    return [text]


def md_row(cells: list[str]) -> str:
    return "| " + " | ".join(c.replace("|", "/").replace("\n", " ").strip() for c in cells) + " |"


def header_rows(rows: list[list[str]]) -> int:
    """How many leading rows are header rows (spanning headers leave blanks or repeats)."""
    n = 1
    while n < min(3, len(rows) - 1):
        row = rows[n - 1]
        filled = [c for c in row if c.strip()]
        spanning = len(filled) < 0.6 * len(row) or len(set(filled)) < 0.7 * len(filled)
        if not spanning:
            break
        n += 1
    return n


def is_data_row(row: list[str]) -> bool:
    """A row holding measured values (decimals or ranges) is data, never a column heading."""
    return any(DATA_RE.search(c) for c in row)


def split_row(row: list[str], budget: int) -> list[list[str]]:
    """A single row too long for one block becomes several rows; the short cells (the row's
    labels) are repeated on each, the long cells are cut at line, sentence or word ends."""
    if est_tokens(md_row(row)) <= budget:
        return [row]
    costs = [est_tokens(c) for c in row]
    long = [i for i, c in enumerate(costs) if c > 40]
    if not long:
        return [row]
    fixed = sum(c for i, c in enumerate(costs) if i not in long) + 2 * len(row)
    share = max(40, (budget - fixed) // len(long))
    cut = {i: split_long(row[i], share) for i in long}
    n = max(len(v) for v in cut.values())
    return [[(cut[i][k] if k < len(cut[i]) else "") if i in cut else c for i, c in enumerate(row)]
            for k in range(n)]


def table_blocks(rows: list[list[str]], budget: int = BLOCK_BUDGET) -> list[str]:
    """Markdown for a table; a long table becomes several tables, each repeating the header."""
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        return []
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    keep = [c for c in range(width) if any(r[c].strip() for r in rows)]
    rows, width = [[r[c] for c in keep] for r in rows], len(keep)
    # pictures across the top of a table are not column headings
    lead = []
    while len(rows) > 1 and all(FIG_ONLY.fullmatch(c.strip()) for c in rows[0] if c.strip()):
        lead += [c.strip() for c in rows[0] if c.strip()]
        rows = rows[1:]
    if is_data_row(rows[0]):
        n_head, head = 0, [md_row([""] * width)]
    else:
        n_head = header_rows(rows) if len(rows) > 2 else 1
        while n_head > 1 and is_data_row(rows[n_head - 1]):
            n_head -= 1
        head = [md_row(r) for r in rows[:n_head]]
    head.insert(1, "|" + "---|" * width)
    head_cost = est_tokens("\n".join(head))
    if head_cost > 0.6 * budget and n_head:     # a "header" this long is ordinary text in cells
        n_head, head = 0, [md_row([""] * width), "|" + "---|" * width]
        head_cost = est_tokens("\n".join(head))
    if lead:
        rows.insert(n_head, [" ".join(lead)] + [""] * (width - 1))
    out, cur, cost = [], [], head_cost
    for row in (part for r in rows[n_head:] for part in split_row(r, budget - head_cost)):
        line = md_row(row)
        c = est_tokens(line)
        if cur and cost + c > budget:
            out.append("\n".join(head + cur))
            cur, cost = [], head_cost
        cur.append(line)
        cost += c
    if cur or not out:
        out.append("\n".join(head + cur))
    return out


class Blocks:
    """Collects (heading, body) blocks and renders them as one markdown file."""

    def __init__(self, budget: int = BLOCK_BUDGET):
        self.budget = budget
        self.blocks: list[tuple[str, list[str]]] = []
        self._heading = ""
        self._body: list[str] = []
        self._cost = 0

    # -- low level -----------------------------------------------------------------------
    def start(self, heading: str) -> None:
        """Begin a new block (the previous one is closed if it has any text)."""
        self.flush()
        self._heading = heading

    def flush(self) -> None:
        if any(line.strip() for line in self._body):
            self.blocks.append((self._heading, self._body))
        self._body, self._cost = [], 0

    def size(self) -> int:
        return self._cost

    # -- content -------------------------------------------------------------------------
    def add(self, text: str, cont_heading: str | None = None) -> None:
        """Add a paragraph; opens a continuation block first if the budget would overflow.
        A paragraph too long for one block is cut at line, sentence or word boundaries."""
        cost = est_tokens(text)
        if cost > self.budget * 1.25:
            for piece in split_long(text, self.budget):
                self._add_one(piece, cont_heading)
            return
        self._add_one(text, cont_heading)

    def _add_one(self, text: str, cont_heading: str | None) -> None:
        cost = est_tokens(text)
        if self._body and self._cost + cost > self.budget:
            heading = cont_heading or self._heading
            self.flush()
            self._heading = heading
        self._body.append(text)
        self._cost += cost

    def add_table(self, rows: list[list[str]], cont_heading: str | None = None) -> None:
        # a short caption already in this block keeps its table's first rows with it
        room = self.budget - self._cost if 0 < self._cost <= 130 else self.budget
        parts = table_blocks(rows, self.budget)
        if room < self.budget and est_tokens(parts[0] if parts else "") > room:
            parts = table_blocks(rows, room)
        for i, part in enumerate(parts):
            cost = est_tokens(part)
            if self._body and (i > 0 or self._cost + cost > self.budget):
                heading = cont_heading or self._heading
                self.flush()
                self._heading = heading
            if i > 0:
                self._body.append("(table continued)")
            self._body.append("\n" + part + "\n")
            self._cost += cost

    # -- output --------------------------------------------------------------------------
    def render(self) -> str:
        self.flush()
        out = []
        for heading, body in self.blocks:
            text = re.sub(r"\n{3,}", "\n\n", "\n".join(body)).strip()
            out.append(f"# {heading}\n\n{text}\n")
        return "\n".join(out)

    def stats(self) -> tuple[int, int]:
        self.flush()
        sizes = [est_tokens(h) + est_tokens("\n".join(b)) for h, b in self.blocks]
        return len(sizes), max(sizes, default=0)


def write_items(text: str, folder, shorten=None) -> int:
    """One file per topic: blocks whose headings match (ignoring '(continued)') go together. Replaces the folder's .md files."""
    import re
    from pathlib import Path
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.glob("*.md"):
        f.unlink()
    groups, order = {}, []
    for part in re.split(r"(?m)^(?=# )", text):
        if not part.strip():
            continue
        head = part.split("\n", 1)[0][2:].replace(" (continued)", "").strip()
        if head not in groups:
            groups[head] = []
            order.append(head)
        groups[head].append(part.strip())
    used = set()
    for n, head in enumerate(order):
        name = shorten(head) if shorten else head
        name = re.sub(r"\s+", " ", re.sub(r"[^\w ,()+.-]", " ", name)).strip(" .,")[:80].strip(" .,(") or f"item {n}"
        base, k = name, 2
        while name.casefold() in used:
            name, k = f"{base} {k}", k + 1
        used.add(name.casefold())
        (folder / (name + ".md")).write_text("\n\n".join(groups[head]) + "\n", encoding="utf-8")
    return len(order)
