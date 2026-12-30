"""Offline copy of Unsloth's document search (same chunking code, same keyword index, same meaning model, same fusion).
  python -I search_sim.py index                      build/refresh build/search from knowledge/
  python -I search_sim.py ask "question" [n]         show the top n pieces
  python -I search_sim.py test tests/questions.json  score every question
Unsloth's own chunking.py is read (never changed) from its install on E:."""
import concurrent.futures as cf, hashlib, importlib.util, json, os, re, sqlite3, sys, types
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
RAG = Path(r"E:\.unsloth\studio\cache\uv\archive-v0\55U4CiJnlYkEFMEy\studio\backend\core\rag")
MODEL, DB, KB = ROOT / ".cache/models/bge-small", ROOT / os.environ.get("SIM_DB", "build/search"), ROOT / os.environ.get("SIM_KB", "knowledge")
sys.stdout.reconfigure(encoding="utf-8")
_S = {}


def tok():
    if "t" not in _S:
        from tokenizers import Tokenizer
        j = json.loads((MODEL / "tokenizer.json").read_text(encoding="utf-8")); j["truncation"] = j["padding"] = None
        _S["t"] = Tokenizer.from_str(json.dumps(j))
    return _S["t"]


def chunker():
    if "c" not in _S:
        pkg = types.ModuleType("ragx"); pkg.__path__ = []; sys.modules["ragx"] = pkg
        par = types.ModuleType("ragx.parsers")
        class Page:
            def __init__(self, text): self.text, self.page_number = text, None
        par.Page = Page; sys.modules["ragx.parsers"] = par
        sys.dont_write_bytecode = True
        spec = importlib.util.spec_from_file_location("ragx.chunking", RAG / "chunking.py")
        m = importlib.util.module_from_spec(spec); sys.modules["ragx.chunking"] = m; spec.loader.exec_module(m)
        _S["c"] = (m, Page)
    return _S["c"]


def chunk_file(path):
    m, Page = chunker()
    count = lambda s: len(tok().encode(s, add_special_tokens=False).ids)
    text = Path(path).read_text(encoding="utf-8")
    return [(str(Path(path).relative_to(KB)), c.text, c.token_count) for c in m.chunk_pages([Page(text)], max_tokens=500, overlap=64, count=count)]


def embed(texts):
    if "s" not in _S:
        import onnxruntime as ort
        o = ort.SessionOptions(); o.intra_op_num_threads = int(os.environ.get("SIM_THREADS", "4"))
        _S["s"] = ort.InferenceSession(str(MODEL / "model.onnx"), o, providers=["CPUExecutionProvider"])
    enc = [tok().encode(t).ids[:512] for t in texts]
    n = max(map(len, enc)); ids = np.zeros((len(enc), n), np.int64); mask = np.zeros_like(ids)
    for i, e in enumerate(enc):
        ids[i, :len(e)] = e; mask[i, :len(e)] = 1
    out = _S["s"].run(None, {"input_ids": ids, "attention_mask": mask, "token_type_ids": np.zeros_like(ids)})[0][:, 0]
    return (out / np.linalg.norm(out, axis=1, keepdims=True)).astype(np.float32)


def index():
    files = sorted(KB.rglob("*.md"))
    DB.mkdir(parents=True, exist_ok=True)
    cache = {}
    if (DB / "emb.npz").exists():
        z = np.load(DB / "emb.npz"); cache = dict(zip(z["h"].tolist(), z["v"]))
    with cf.ProcessPoolExecutor(int(os.environ.get("SIM_PROCS", "12"))) as ex:
        rows = [r for rs in ex.map(chunk_file, files, chunksize=16) for r in rs]
        hs = [hashlib.sha1(r[1].encode()).hexdigest() for r in rows]
        todo = sorted({h: r[1] for h, r in zip(hs, rows) if h not in cache}.items(), key=lambda kv: len(kv[1]))
        groups = [todo[i:i + 16] for i in range(0, len(todo), 16)]
        for g, v in zip(groups, ex.map(embed, [[t for _, t in g] for g in groups])):
            cache.update({h: x for (h, _), x in zip(g, v)})
    np.savez(DB / "emb.npz", h=np.array(list(dict.fromkeys(hs))), v=np.stack([cache[h] for h in dict.fromkeys(hs)]))
    np.save(DB / "vec.npy", np.stack([cache[h] for h in hs]))
    (DB / "s.db").unlink(missing_ok=True)
    c = sqlite3.connect(DB / "s.db", check_same_thread=False)
    c.execute("CREATE TABLE chunks(id INTEGER PRIMARY KEY, file, text, tokens)")
    c.execute("CREATE VIRTUAL TABLE fts USING fts5(text, cid UNINDEXED, tokenize='porter unicode61')")
    c.executemany("INSERT INTO chunks VALUES(?,?,?,?)", [(i, *r) for i, r in enumerate(rows)])
    c.executemany("INSERT INTO fts(text,cid) VALUES(?,?)", [(r[1], i) for i, r in enumerate(rows)])
    c.commit()
    tk = [r[2] for r in rows]
    print(len(files), "files", len(rows), "pieces; tokens mean", round(sum(tk) / len(tk)), "max", max(tk), "| newly embedded", len(todo))


def search(q, k=10):
    if "db" not in _S:
        _S["db"] = sqlite3.connect(DB / "s.db", check_same_thread=False); _S["v"] = np.load(DB / "vec.npy")
    words = re.findall(r"\w+", q.lower())
    lex = [r[0] for r in _S["db"].execute("SELECT cid, bm25(fts) s FROM fts WHERE fts MATCH ? ORDER BY s LIMIT 30", (" OR ".join(f'"{w}"' for w in words),))]
    sim = _S["v"] @ embed([q])[0]
    den = np.argsort(-sim)[:30].tolist()
    f = {}
    for L in (lex, den):
        for r, i in enumerate(L):
            f[i] = f.get(i, 0) + 1 / (61 + r)
    top = sorted(f, key=lambda i: -f[i])[:k]
    return [(i, *_S["db"].execute("SELECT file,text FROM chunks WHERE id=?", (i,)).fetchone(), float(sim[i]), lex.index(i) + 1 if i in lex else 0, den.index(i) + 1 if i in den else 0) for i in top]


norm = lambda s: re.sub(r"\s+", " ", s.replace("–", "-").replace("−", "-").replace("­", "").replace("**", "")).lower()


def test(path):
    Q = json.loads(Path(path).read_text(encoding="utf-8")); r1 = r3 = r10 = n = 0
    for q in Q:
        if not q.get("must"):
            continue
        n += 1; hits = search(q["ask"]); rank = 0
        for j, h in enumerate(hits, 1):
            if all(any(norm(a) in norm(h[2]) for a in m.split("||")) for m in q["must"]) and (not q.get("pages") or any(f"[{p}]" in h[2] for p in q["pages"])):
                rank = j; break
        both = rank or all(any(any(norm(a) in norm(h[2]) for a in m.split("||")) for h in hits) for m in q["must"])
        r1 += rank == 1; r3 += 0 < rank <= 3; r10 += rank > 0
        if not 0 < rank <= 3:
            print(f"#{q['id']} rank {rank or 'NOT FOUND'}{'' if rank or not both else ' (spread over pieces)'} | {q['ask']}")
            for h in hits[:4]:
                print("      ", round(h[3], 2), f"kw{h[4]} mean{h[5]}", h[2].split("\n")[0][:120])
    print(f"{n} questions: first {r1}, top three {r3}, top ten {r10}")


if __name__ == "__main__":
    if sys.argv[1] == "index": index()
    elif sys.argv[1] == "ask":
        for h in search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10):
            print(round(h[3], 3), f"kw{h[4]} mean{h[5]}", h[1]); print("   ", h[2][:300].replace("\n", " / "))
    else: test(sys.argv[2])
