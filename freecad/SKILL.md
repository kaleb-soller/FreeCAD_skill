---
name: freecad
description: Create, modify, and automate FreeCAD models using its Python API (parametric Part, PartDesign, Sketcher, Draft, TechDraw, Assembly). Use when the user asks to design a 3D part, write FreeCAD macros/scripts, run FreeCAD headless, export STEP/STL/DXF, or needs FreeCAD API/wiki documentation lookups.
---

# FreeCAD Skill

## API lookup (do this before guessing or grepping)
Docs are ~2,100 wiki pages in `docs/<version>/*.md`, indexed in `index.db` (SQLite FTS5). Never read whole doc files; search, then read only the returned line range.

```
python scripts/fcdb.py search makeBox cylinder -n 5      # ranked hits: heading, file:start-end, snippet
python scripts/fcdb.py read docs/26.3/Part_API.md -l 120-160   # exact slice from a hit
python scripts/fcdb.py list --like Sketcher               # find page titles
```
Rules: keep `-n` <= 10; answer from the snippet when possible; try different words before falling back to grep. `--page "Base API"` restricts to one page, `-v 26.3` to one version.

`index.db` is git-ignored and auto-builds on first query from `docs/`. If `docs/` is empty: `python scripts/fcdb.py fetch` (downloads English wiki pages from User_hub, FreeCAD_API, Base_API, Category:User_Documentation, Category:Poweruser_Documentation; no translations).

Installed-version check: `python scripts/fcdb.py version` (finds FreeCADCmd, compares to docs versions; override with env `FREECADCMD`). `python scripts/fcdb.py check Part.makeBox ...` confirms a symbol exists in the installed build; run it on any API you take from the docs before using it.

**Keep the index current (required):** after ANY change to `docs/` (edit, add, delete, fetch) or to `scripts/fcdb.py`, run `python scripts/fcdb.py build` (incremental by mtime; use `build --rebuild` after changing chunking/schema/tokenizer). `write`/`update`/`delete`/`fetch` already reindex; do the explicit `build` after any manual file edit.

Maintenance: `build [--rebuild]`, `write <title>` (stdin), `update <title> --find X --replace Y`, `delete <title>`, `index <file>`, `stats`, `sql "SELECT ..."`. Run `python scripts/fcdb.py -h` for details. Add a new version with `fetch -v <ver>`; docs are kept per version under `docs/<ver>/`.

## Workflow
1. Clarify dimensions, units (mm default), and output format.
2. Look up unfamiliar API via the search above; write a script using `scripts/` helpers and `references/` patterns.
3. Run headless: `freecadcmd script.py` (see `references/headless.md`).
4. Verify: check `shape.isValid()`, volume, bounding box; export.

## Principles
- Parametric first: named parameters at top of script, no magic numbers.
- Prefer PartDesign (Body + Sketch + Pad/Pocket) for editable parts; Part primitives for quick geometry.
- Always `doc.recompute()` before reading shape properties.
- Scripts must be portable: no user-specific paths; take paths as arguments.

## References
- `references/api-cheatsheet.md` — common API patterns
- `references/headless.md` — running and exporting without GUI
