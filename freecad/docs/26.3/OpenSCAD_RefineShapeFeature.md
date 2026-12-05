# OpenSCAD RefineShapeFeature
<!-- source: https://wiki.freecad.org/OpenSCAD_RefineShapeFeature | version: 26.3 | category: User_Documentation -->

Remove Subtree Mirror Mesh Feature OpenSCAD

| OpenSCAD RefineShapeFeature |
| Menu location |
|---|
| OpenSCAD → Refine Shape Feature |
| Workbenches |
|---|
| OpenSCAD |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Part RefineShape |
|  |

## Description

Cleans unnecessary lines. After a Boolean operation, some lines defining the previous form remain visible, this tool creates a copy of the totally cleaned.

## Usage

1. Select the shape to be cleaned.
2. Select the **OpenSCAD →  Refine Shape Feature** option from the menu.
3. A parent-object is created and totally cleaned, the original object is rendered hidden.

## Limitations

- The refinement algorithm only works on shells. Therefore it iterates over the shells of the input shape and then for each shell it creates a new shell with joined faces wherever possible. This means if your input shape is only a face, wire, edge or vertex then the algorithm does nothing.

## Notes

- The function does not modify the existing shape, but returns a new shape.
- The function is normally used as last step in the modelling history.
- The function can help to get difficult fillets to work.
- The function is intended to stop 3D printers from printing unwanted edges.

Remove Subtree Mirror Mesh Feature OpenSCAD OpenSCAD

- **Tools:** Replace Object, Remove Objects and Children, Refine Shape Feature, Mirror Mesh Feature, Scale Mesh Feature, Resize Mesh Feature, Increase Tolerance Feature, Convert Edges to Faces, Expand Placements, Explode Group, Add OpenSCAD Element, Mesh Boolean, Hull, Minkowski Sum

---

- **Additional:** Preferences, Import OpenSCAD code, CSG
User documentation

- **Getting started**
- **Installation:** Download, Windows, Linux, Mac, Additional components, Docker, AppImage, Ubuntu Snap
- **Basics:** About FreeCAD, Interface, Mouse navigation, Selection methods, Object name, Preferences, Workbenches, Document structure, Properties, Help FreeCAD, Donate

---

- **Help:** Tutorials, Video tutorials
- **Workbenches:** Std Base, Assembly, BIM, CAM, Draft, FEM, Inspection, Material, Mesh, OpenSCAD, Part, PartDesign, Points, Reverse Engineering, Robot, Sketcher, Spreadsheet, Surface, TechDraw, Test Framework

---

- **Addons:** Addon Manager, External workbenches, Scripting and macros

---

- **Hubs:** User hub, Power users hub, Developer hub
