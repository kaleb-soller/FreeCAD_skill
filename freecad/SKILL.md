---
name: freecad
description: Create, modify, and automate FreeCAD models via its Python API (Part, PartDesign, Sketcher, Draft, TechDraw, Assembly). Use for designing 3D parts, FreeCAD macros/scripts, headless runs, STEP/STL/DXF export, or FreeCAD API/wiki lookups.
---

# FreeCAD

## API lookup (before guessing or grepping)
Never read whole doc files. Search, then read only the returned range.
```
python scripts/fcdb.py search makeBox cylinder -n 5     # heading, file:start-end, snippet
python scripts/fcdb.py read docs/26.3/Part_API.md -l 120-160
python scripts/fcdb.py check Part.makeBox               # symbol exists in installed build?
```
- Keep `-n` <= 10; answer from the snippet if possible; retry with other words before grep.
- Run `check` on any API taken from docs before using it.
- After ANY change to `docs/` or `scripts/fcdb.py`: `python scripts/fcdb.py build`.
- Other commands (fetch, write, update, delete, stats, sql, version): `references/fcdb.md`.

## Workflow
1. Confirm dimensions, units (mm), output format.
2. Look up unfamiliar API; write the script.
3. Run headless: `FreeCADCmd script.py` (`references/headless.md`).
4. Verify `shape.isValid()`, volume, bounding box; export.

## Rules
- Named parameters at top; no magic numbers.
- PartDesign (Body + Sketch + Pad/Pocket) for editable parts; Part primitives for quick geometry.
- `doc.recompute()` before reading shapes.
- No user-specific paths; take paths as arguments.
- Print one-line results only (no banners, no screenshots) to save tokens.

## References
`references/api-cheatsheet.md`, `references/headless.md`, `references/fcdb.md`
