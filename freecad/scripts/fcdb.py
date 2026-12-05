#!/usr/bin/env python3
"""FreeCAD wiki docs: fetch -> markdown -> SQLite FTS5 index -> lookup/CRUD.

Stdlib only. Docs live in  freecad/docs/<version>/<slug>.md  (committed).
The index lives in         freecad/index.db                  (git-ignored, auto-built).

Usage:  python fcdb.py <command> [options]

  fetch   [--version V] [--force]      download English wiki pages -> docs/<V>/*.md, then index
  build   [--version V] [--rebuild]    (re)index docs on disk (incremental by mtime)
  search  <words...> [-n 10] [--version V] [--page TITLE]   ranked hits with file + line range
  read    <file|title> [--lines A-B]   print a file or an exact line slice
  list    [--like SUBSTR] [--version V]  list indexed pages
  write   <title> [--file F] [--version V]  create/overwrite a page from stdin or F, and index it
  update  <title> --find X --replace Y [--version V]  text replace inside a page, and re-index
  delete  <title> [--version V]        remove page file + index rows
  index   <file>                       (re)index a single file
  stats                                counts per version
  sql     "<SELECT ...>"               read-only SQL against index.db
  version                              find installed FreeCAD, print its version vs docs versions
  check   <dotted.name> [...]          confirm symbols exist in the installed build (e.g. Part.makeBox)
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
DOCS_DIR = SKILL_DIR / "docs"
DB_PATH = SKILL_DIR / "index.db"
DEFAULT_VERSION = "26.3"  # wiki "current" content = latest release (26.3); a few pages also exist as /1.0 /1.1 variants (skipped)
WIKI = "https://wiki.freecad.org"
UA = "freecad-skill-builder/1.0"
SEED_PAGES = ["User_hub", "FreeCAD_API", "Base_API"]
SEED_CATEGORIES = ["User_Documentation", "Poweruser_Documentation"]
MAX_CHUNK_LINES = 100

SCHEMA = """
CREATE TABLE IF NOT EXISTS pages(
  version TEXT, title TEXT, file TEXT PRIMARY KEY, category TEXT, url TEXT, mtime REAL, lines INTEGER);
CREATE INDEX IF NOT EXISTS idx_pages_title ON pages(version, title);
CREATE VIRTUAL TABLE IF NOT EXISTS docs USING fts5(
  heading, summary, body,
  version UNINDEXED, file UNINDEXED, start_line UNINDEXED, end_line UNINDEXED,
  tokenize='porter unicode61 tokenchars ''_''');
CREATE TABLE IF NOT EXISTS terms(
  version TEXT, term TEXT, file TEXT, line INTEGER);
CREATE INDEX IF NOT EXISTS idx_terms_term ON terms(term);
"""


# ---------------------------------------------------------------- HTML -> markdown
class MD(HTMLParser):
    VOID = {"br", "img", "hr", "meta", "link", "input", "wbr"}
    SKIP_TAGS = {"script", "style", "nav", "noscript", "sup"}
    SKIP_CLASS = {"mw-editsection", "toc", "mw-pt-languages", "navbox", "noprint",
                  "printfooter", "catlinks", "mw-empty-elt", "magnify"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.stack: list[tuple[str, bool]] = []  # (tag, skipping)
        self.skip = 0
        self.pre = 0
        self.lists: list[list] = []  # [ordered, counter]
        self.row: list[str] | None = None
        self.cell: list[str] | None = None
        self.header_row = False

    def w(self, s: str):
        if self.skip:
            return
        (self.cell if self.cell is not None else self.out).append(s)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.VOID:
            if tag == "br":
                self.w(" " if self.cell is not None else "\n")
            elif tag == "hr":
                self.w("\n\n---\n\n")
            return
        classes = set((a.get("class") or "").split())
        skipping = tag in self.SKIP_TAGS or bool(classes & self.SKIP_CLASS) or a.get("id") == "toc"
        self.stack.append((tag, skipping))
        if skipping:
            self.skip += 1
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.w("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "p":
            self.w("\n\n")
        elif tag == "pre":
            self.pre += 1
            self.w("\n\n```\n")
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("b", "strong"):
            self.w("**")
        elif tag in ("i", "em"):
            self.w("*")
        elif tag in ("ul", "ol"):
            self.lists.append([tag == "ol", 0])
            self.w("\n")
        elif tag == "li":
            depth = max(len(self.lists) - 1, 0)
            if self.lists and self.lists[-1][0]:
                self.lists[-1][1] += 1
                mark = f"{self.lists[-1][1]}."
            else:
                mark = "-"
            self.w("\n" + "  " * depth + mark + " ")
        elif tag == "dt":
            self.w("\n\n**")
        elif tag == "dd":
            self.w("\n: ")
        elif tag == "table":
            self.w("\n\n")
        elif tag == "tr":
            self.row = []
            self.header_row = False
        elif tag in ("td", "th"):
            self.cell = []
            self.header_row = self.header_row or tag == "th"

    def handle_endtag(self, tag):
        if tag in self.VOID or not any(t == tag for t, _ in self.stack):
            return
        while self.stack:
            t, skipping = self.stack.pop()
            if skipping:
                self.skip -= 1
            self._close(t, skipping)
            if t == tag:
                break

    def _close(self, tag, skipping):
        if skipping:
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.w("\n")
        elif tag == "pre":
            self.pre -= 1
            self.w("\n```\n")
        elif tag == "code" and not self.pre:
            self.w("`")
        elif tag in ("b", "strong", "dt"):
            self.w("**")
        elif tag in ("i", "em"):
            self.w("*")
        elif tag in ("ul", "ol"):
            if self.lists:
                self.lists.pop()
            self.w("\n")
        elif tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append(re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "\\|"))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.out.append("| " + " | ".join(self.row) + " |\n")
            if self.header_row:
                self.out.append("|" + "---|" * len(self.row) + "\n")
            self.row = None

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre:
            self.w(data)
        else:
            data = re.sub(r"\s+", " ", data)
            if data.strip() or (self.out and not self.out[-1].endswith(("\n", " "))):
                self.w(data)

    def markdown(self) -> str:
        text = "".join(self.out)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip() + "\n"


def html_to_md(raw: str) -> str:
    p = MD()
    p.feed(raw)
    p.close()
    return p.markdown()


# ---------------------------------------------------------------- fetching
def api(**params):
    params.update(format="json", formatversion="2")
    url = f"{WIKI}/api.php?" + urllib.parse.urlencode(params)
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception:  # noqa: BLE001
            if attempt == 5:
                raise
            time.sleep(5 * (attempt + 1))
    return {}


TRANSLATION_SUFFIX = re.compile(r"/([a-z]{2,3}(-[a-zA-Z]+)?|\d+(\.\d+)*)$")


def english_main(title: str) -> bool:
    return not TRANSLATION_SUFFIX.search(title)


def category_members(cat: str, seen: set[str] | None = None) -> list[str]:
    seen = seen if seen is not None else set()
    if cat in seen:
        return []
    seen.add(cat)
    titles, cont = [], {}
    while True:
        d = api(action="query", list="categorymembers", cmtitle=f"Category:{cat}", cmlimit=500, **cont)
        for m in d["query"]["categorymembers"]:
            if m["ns"] == 0:
                titles.append(m["title"])
            elif m["ns"] == 14:
                titles += category_members(m["title"].split(":", 1)[1].replace(" ", "_"), seen)
        if "continue" not in d:
            break
        cont = {"cmcontinue": d["continue"]["cmcontinue"]}
    return titles


def slug(title: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", title.replace("/", "__")).strip("_")


def page_path(version: str, title: str) -> Path:
    return DOCS_DIR / version / f"{slug(title)}.md"


def fetch_page(version: str, title: str, category: str) -> str:
    d = api(action="parse", page=title, prop="text", redirects=1, disablelimitreport=1)
    if "parse" not in d:
        return f"skip {title}: {d.get('error', {}).get('info', 'error')}"
    real = d["parse"]["title"]
    body = html_to_md(d["parse"]["text"])
    url = f"{WIKI}/{urllib.parse.quote(real.replace(' ', '_'))}"
    header = f"# {real}\n<!-- source: {url} | version: {version} | category: {category} -->\n\n"
    if body.startswith(f"# {real}\n"):
        body = body.split("\n", 1)[1].lstrip("\n")
    p = page_path(version, title)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(header + body, encoding="utf-8", newline="\n")
    return ""


def cmd_fetch(a):
    jobs: dict[str, str] = {t.replace("_", " "): "Seed" for t in SEED_PAGES}
    for c in SEED_CATEGORIES:
        print(f"listing Category:{c} ...", flush=True)
        for t in category_members(c):
            jobs.setdefault(t, c)
    jobs = {t: c for t, c in jobs.items() if english_main(t)}
    todo = {t: c for t, c in jobs.items() if a.force or not page_path(a.version, t).exists()}
    print(f"{len(jobs)} pages ({len(todo)} to download) -> docs/{a.version}/", flush=True)

    def work(item):
        t, c = item
        try:
            return fetch_page(a.version, t, c)
        except Exception as e:  # noqa: BLE001
            return f"fail {t}: {e}"

    with ThreadPoolExecutor(max_workers=2) as ex:
        for i, msg in enumerate(ex.map(work, todo.items()), 1):
            if msg:
                print(msg, flush=True)
            if i % 50 == 0:
                print(f"  {i}/{len(todo)}", flush=True)
    cmd_build(argparse.Namespace(version=a.version, rebuild=False))


# ---------------------------------------------------------------- indexing
def connect() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH)
    con.executescript(SCHEMA)
    return con


def chunk(lines: list[str], title: str):
    """Yield (heading_path, summary, body, start_line, end_line) per #..### section."""
    in_fence, fenced = False, []
    for l in lines:
        if l.startswith("```"):
            in_fence = not in_fence
        fenced.append(in_fence)
    starts = [i for i, l in enumerate(lines) if re.match(r"#{1,3} ", l) and not fenced[i]]
    if not starts or starts[0] != 0:
        starts.insert(0, 0)
    for n, s in enumerate(starts):
        e = starts[n + 1] if n + 1 < len(starts) else len(lines)
        h = lines[s].lstrip("# ").strip() if lines[s].startswith("#") else title
        heading = h if h == title else f"{title} > {h}"
        i = s
        while i < e:
            j = min(i + MAX_CHUNK_LINES, e)
            if j < e:  # split oversized sections at a blank line outside code fences
                k = j
                while k > i + 20 and (lines[k].strip() != "" or fenced[k]):
                    k -= 1
                if k > i + 20:
                    j = k
            block = lines[i:j]
            summary = next((x.strip() for x in block[1:]
                            if x.strip() and not x.startswith(("#", "<!--", "```"))), "")[:200]
            yield heading, summary, "\n".join(block), i + 1, j
            i = j


def rel(p: Path) -> str:
    return p.resolve().relative_to(SKILL_DIR).as_posix()


def index_file(con: sqlite3.Connection, p: Path):
    f = rel(p)
    version = p.parent.name
    for t in ("docs", "pages", "terms"):
        con.execute(f"DELETE FROM {t} WHERE file=?", (f,))
    text = p.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    if not lines:
        return
    title = lines[0].lstrip("# ").strip()
    m = re.search(r"<!-- source: (\S+) \| version: (\S+) \| category: (.*?) -->", text)
    url, cat = (m.group(1), m.group(3)) if m else ("", "")
    con.execute("INSERT INTO pages VALUES(?,?,?,?,?,?,?)",
                (version, title, f, cat, url, p.stat().st_mtime, len(lines)))
    con.execute("INSERT INTO terms VALUES(?,?,?,?)", (version, title, f, 1))
    for h, s, b, a, z in chunk(lines, title):
        con.execute("INSERT INTO docs VALUES(?,?,?,?,?,?,?)", (h, s, b, version, f, a, z))
        if " > " in h:
            con.execute("INSERT INTO terms VALUES(?,?,?,?)", (version, h.split(" > ", 1)[1], f, a))


def cmd_build(a):
    con = connect()
    if getattr(a, "rebuild", False):
        for t in ("docs", "pages", "terms"):
            con.execute(f"DELETE FROM {t}")
    known = {r[0]: r[1] for r in con.execute("SELECT file, mtime FROM pages")}
    version = getattr(a, "version", None)
    if version:
        versions = [version]
    else:
        versions = [d.name for d in DOCS_DIR.iterdir() if d.is_dir()] if DOCS_DIR.exists() else []
    seen, n = set(), 0
    for v in versions:
        for p in sorted((DOCS_DIR / v).glob("*.md")):
            f = rel(p)
            seen.add(f)
            if known.get(f) == p.stat().st_mtime:
                continue
            index_file(con, p)
            n += 1
    for f in set(known) - seen:  # file deleted from disk
        if not version or f.startswith(f"docs/{version}/"):
            for t in ("docs", "pages", "terms"):
                con.execute(f"DELETE FROM {t} WHERE file=?", (f,))
    con.commit()
    total = con.execute("SELECT count(*) FROM pages").fetchone()[0]
    print(f"indexed {n} changed file(s); {total} pages total -> {DB_PATH.name}")


def ensure_db():
    """db is git-ignored: build on first use, refresh when docs changed on disk."""
    if not any(DOCS_DIR.glob("*/*.md")):
        sys.exit("No docs on disk. Run: python scripts/fcdb.py fetch")
    if not DB_PATH.exists():
        print("index.db missing - building from docs/ ...", file=sys.stderr)
        cmd_build(argparse.Namespace(version=None, rebuild=False))
        return
    con = connect()
    known = {r[0]: r[1] for r in con.execute("SELECT file, mtime FROM pages")}
    con.close()
    disk = {rel(p): p.stat().st_mtime for p in DOCS_DIR.glob("*/*.md")}
    if disk != known:
        cmd_build(argparse.Namespace(version=None, rebuild=False))


# ---------------------------------------------------------------- queries
def fts_query(words: list[str], op: str = " ") -> str:
    toks = [t for w in words for t in re.findall(r"[A-Za-z0-9_]+", w)]
    if not toks:
        sys.exit("empty query")
    parts = [f'"{t}"' for t in toks[:-1]] + [f'"{toks[-1]}"*']
    return op.join(parts)


def cmd_search(a):
    ensure_db()
    con = connect()
    sql = ("SELECT heading, file, start_line, end_line, snippet(docs, 2, '[', ']', '...', 16) "
           "FROM docs WHERE docs MATCH ? {where} ORDER BY bm25(docs, 10, 3, 1) LIMIT ?")
    where, extra = "", []
    if a.version:
        where += " AND version = ?"
        extra.append(a.version)
    if a.page:
        where += " AND file LIKE ?"
        extra.append(f"%/{slug(a.page)}.md")
    rows = con.execute(sql.format(where=where), [fts_query(a.words)] + extra + [a.n]).fetchall()
    if not rows:  # relax: OR the terms
        rows = con.execute(sql.format(where=where),
                           [fts_query(a.words, " OR ")] + extra + [a.n]).fetchall()
    for h, f, s, e, snip in rows:
        snip = re.sub(r"\s+", " ", snip)
        print(f"{h}\n  {f}:{s}-{e}\n  {snip}")
    if not rows:
        print("no match; try other words or: sql \"SELECT * FROM terms WHERE term LIKE '%x%' LIMIT 10\"")


def resolve(arg: str, version: str | None) -> Path:
    for c in (Path(arg), SKILL_DIR / arg):
        if c.is_file():
            return c.resolve()
    c = page_path(version or DEFAULT_VERSION, arg)
    if c.is_file():
        return c
    hits = list(DOCS_DIR.glob(f"*/{slug(arg)}.md"))
    if hits:
        return hits[0]
    sys.exit(f"not found: {arg}")


def cmd_read(a):
    p = resolve(a.target, a.version)
    lines = p.read_text(encoding="utf-8").splitlines()
    s, e = 1, len(lines)
    m = re.fullmatch(r"(\d+)(?:-(\d+))?", a.lines or "")
    if m:
        s = int(m.group(1))
        e = int(m.group(2) or s)
    print("\n".join(lines[s - 1:e]))


def cmd_list(a):
    ensure_db()
    con = connect()
    sql, args = "SELECT title, file, lines FROM pages WHERE 1=1", []
    if a.version:
        sql += " AND version=?"
        args.append(a.version)
    if a.like:
        sql += " AND title LIKE ?"
        args.append(f"%{a.like}%")
    for t, f, n in con.execute(sql + " ORDER BY title LIMIT ?", args + [a.n]):
        print(f"{t}\t{f}\t{n} lines")


def cmd_stats(_):
    ensure_db()
    con = connect()
    for v, n, l in con.execute("SELECT version, count(*), sum(lines) FROM pages GROUP BY version"):
        print(f"version {v}: {n} pages, {l} lines")


def cmd_sql(a):
    ensure_db()
    if not re.match(r"\s*(select|with)\b", a.query, re.I):
        sys.exit("read-only: SELECT only")
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    for row in con.execute(a.query):
        print("\t".join(str(c) for c in row))


# ---------------------------------------------------------------- CRUD
def cmd_write(a):
    body = Path(a.file).read_text(encoding="utf-8") if a.file else sys.stdin.read()
    p = page_path(a.version, a.title)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not body.lstrip().startswith("# "):
        body = f"# {a.title}\n<!-- source: local | version: {a.version} | category: Local -->\n\n{body}"
    p.write_text(body, encoding="utf-8", newline="\n")
    con = connect()
    index_file(con, p)
    con.commit()
    print(f"wrote {rel(p)}")


def cmd_update(a):
    p = resolve(a.title, a.version)
    text = p.read_text(encoding="utf-8")
    if a.find not in text:
        sys.exit("--find text not found")
    p.write_text(text.replace(a.find, a.replace), encoding="utf-8", newline="\n")
    con = connect()
    index_file(con, p)
    con.commit()
    print(f"updated {rel(p)}")


def cmd_delete(a):
    p = resolve(a.title, a.version)
    f = rel(p)
    con = connect()
    for t in ("docs", "pages", "terms"):
        con.execute(f"DELETE FROM {t} WHERE file=?", (f,))
    con.commit()
    p.unlink()
    print(f"deleted {f}")


def cmd_index(a):
    p = resolve(a.file, None)
    con = connect()
    index_file(con, p)
    con.commit()
    print(f"indexed {rel(p)}")


# ---------------------------------------------------------------- installed FreeCAD
def find_freecadcmd() -> str | None:
    """Locate FreeCADCmd: $FREECADCMD, PATH, then common install dirs (newest first)."""
    env = os.environ.get("FREECADCMD")
    if env and Path(env).is_file():
        return env
    for name in ("FreeCADCmd", "freecadcmd", "FreeCADCmd.exe"):
        w = shutil.which(name)
        if w:
            return w
    home = Path.home()
    pats = [
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "FreeCAD*", "bin", "FreeCADCmd.exe"),
        os.path.join(os.environ.get("ProgramFiles", ""), "FreeCAD*", "bin", "FreeCADCmd.exe"),
        str(home / "AppData/Local/Programs/FreeCAD*/bin/FreeCADCmd.exe"),
        "/usr/bin/freecadcmd", "/usr/local/bin/freecadcmd", "/snap/bin/freecad.cmd",
        "/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd",
        str(home / "Applications/FreeCAD*.AppImage"),
    ]
    hits = sorted((h for p in pats if p for h in glob.glob(p)), reverse=True)
    return hits[0] if hits else None


def run_freecad(code: str) -> str:
    exe = find_freecadcmd()
    if not exe:
        sys.exit("FreeCADCmd not found. Set FREECADCMD=<path to FreeCADCmd> or add it to PATH.")
    r = subprocess.run([exe, "-c", code], capture_output=True, text=True, timeout=120)
    return r.stdout + r.stderr


def cmd_version(_):
    exe = find_freecadcmd()
    if not exe:
        sys.exit("FreeCADCmd not found. Set FREECADCMD=<path to FreeCADCmd> or add it to PATH.")
    out = run_freecad("import FreeCAD as A; v=A.Version(); print('FCVER=' + '.'.join(v[:3]) + '|' + '|'.join(v[3:]))")
    m = re.search(r"FCVER=(\S+)", out)
    if not m:
        sys.exit(f"could not read version from {exe}:\n{out[-500:]}")
    full, _, extra = m.group(1).partition("|")
    mm = ".".join(full.split(".")[:2])
    docs = sorted(d.name for d in DOCS_DIR.iterdir() if d.is_dir()) if DOCS_DIR.exists() else []
    print(f"installed: {full} ({exe})\nbuild info: {extra}\ndocs on disk: {', '.join(docs) or 'none'}")
    if mm in docs:
        print(f"MATCH: use docs/{mm}/ (default -v {mm})")
    else:
        print(f"NO MATCH: no docs for {mm}. Nearest: {docs[-1] if docs else 'none'}. "
              f"Run: python scripts/fcdb.py fetch -v {mm}  (wiki serves latest content; verify with `check`)")


def cmd_check(a):
    code = (
        "import importlib\n"
        f"for n in {a.names!r}:\n"
        "    parts=n.split('.'); o=None\n"
        "    for i in range(len(parts),0,-1):\n"
        "        try:\n"
        "            o=importlib.import_module('.'.join(parts[:i])); rest=parts[i:]; break\n"
        "        except Exception: pass\n"
        "    else:\n"
        "        print('CHK MISSING '+n+' (module not importable)'); continue\n"
        "    try:\n"
        "        for r in rest: o=getattr(o,r)\n"
        "        d=(getattr(o,'__doc__',None) or '').strip().splitlines()\n"
        "        print('CHK OK '+n+' ['+type(o).__name__+'] '+(d[0][:100] if d else ''))\n"
        "    except AttributeError:\n"
        "        print('CHK MISSING '+n)\n"
    )
    out = run_freecad(code)
    lines = [l for l in out.splitlines() if l.startswith("CHK ")]
    print("\n".join(l[4:] for l in lines) or out[-500:])
    if any(l.startswith("CHK MISSING") for l in lines):
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *args):
        sp = sub.add_parser(name)
        for flags, opts in args:
            sp.add_argument(*flags, **opts)
        sp.set_defaults(fn=fn)

    V = (["--version", "-v"], {"default": None})
    VD = (["--version", "-v"], {"default": DEFAULT_VERSION})
    add("fetch", cmd_fetch, VD, (["--force"], {"action": "store_true"}))
    add("build", cmd_build, V, (["--rebuild"], {"action": "store_true"}))
    add("search", cmd_search, (["words"], {"nargs": "+"}), (["-n"], {"type": int, "default": 10}), V,
        (["--page"], {"default": None}))
    add("read", cmd_read, (["target"], {}), (["--lines", "-l"], {"default": None}), V)
    add("list", cmd_list, (["--like"], {"default": None}), (["-n"], {"type": int, "default": 50}), V)
    add("write", cmd_write, (["title"], {}), (["--file"], {"default": None}), VD)
    add("update", cmd_update, (["title"], {}), (["--find"], {"required": True}),
        (["--replace"], {"required": True}), V)
    add("delete", cmd_delete, (["title"], {}), V)
    add("index", cmd_index, (["file"], {}))
    add("stats", cmd_stats)
    add("sql", cmd_sql, (["query"], {}))
    add("version", cmd_version)
    add("check", cmd_check, (["names"], {"nargs": "+"}))
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    a.fn(a)


if __name__ == "__main__":
    main()
