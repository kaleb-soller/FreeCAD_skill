---
name: freecad
description: Create, modify, and automate FreeCAD models using its Python API (parametric Part, PartDesign, Sketcher, Draft, TechDraw, Assembly). Use when the user asks to design a 3D part, write FreeCAD macros/scripts, run FreeCAD headless, or export STEP/STL/DXF.
---

# FreeCAD Skill

## Workflow
1. Clarify dimensions, units (mm default), and output format.
2. Write a script using `scripts/` helpers and `references/` patterns.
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
