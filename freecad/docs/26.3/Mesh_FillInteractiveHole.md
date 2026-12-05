# Mesh FillInteractiveHole
<!-- source: https://wiki.freecad.org/Mesh_FillInteractiveHole | version: 26.3 | category: User_Documentation -->

FillupHoles AddFacet Mesh

| Mesh FillInteractiveHole |
| Menu location |
|---|
| Meshes → Close Holes |
| Workbenches |
|---|
| Mesh |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Mesh FillupHoles, Mesh AddFacet |
|  |

## Description

The **Mesh FillInteractiveHole** command fills selected holes in mesh objects.

## Usage

1. There are several ways to invoke the command:

  - Press the Close Holes button.
  - Select the **Meshes →  Close Holes** option from the menu.

2. The cursor changes to a triangle icon.
3. Select a face that shares an edge with the hole you wish to close.
4. The hole is closed.
5. Optionally repeat this to close additional holes.
6. If required you can use Std Undo to undo the last action of the command.
7. Select the **Leave Hole-Filling Mode** option from the 3D View context menu to finish the command.

## Notes

- If the edges of a hole do not lie in the same plane, the result of the command can depend on the selected face.

FillupHoles AddFacet Mesh Mesh

- **Miscellaneous:** Import Mesh, Export Mesh, Mesh From Shape, Regular solid, Unwrap Mesh, Unwrap Face
- **Modifying:** Harmonize Normals, Flip Normals, Fill Holes, Close Holes, Add Triangle, Remove Components, Remove Components Manually, Smooth, Refinement, Decimate, Scale

---

- **Boolean:** Union, Intersection, Difference
- **Cutting:** Cut, Trim, Trim With Plane, Section From Plane, Cross-Sections
- **Components and segmentation:** Merge, Split by Components, Segmentation, Segmentation From Best-Fit Surfaces

---

- **Analyze:** Evaluate and Repair, Face Info, Curvature Plot, Curvature Info, Evaluate Solid, Bounding Box Info
- **Additional:** Import Export Preferences, OpenSCAD Workbench, Mesh Scripting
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
