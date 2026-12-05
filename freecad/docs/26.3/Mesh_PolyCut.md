# Mesh PolyCut
<!-- source: https://wiki.freecad.org/Mesh_PolyCut | version: 26.3 | category: User_Documentation -->

Difference PolyTrim Mesh

| Mesh PolyCut |
| Menu location |
|---|
| Meshes → Cutting → Cut |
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
| Mesh PolyTrim, Mesh TrimByPlane |
|  |

## Description

The **Mesh PolyCut** command cuts whole faces from mesh objects.

## Usage

1. During the command the 3D View cannot be changed. It is advisable to properly line up the 3d View first.
2. Select one or more mesh objects.
3. There are several ways to invoke the command:

  - Press the Cut button.
  - Select the **Meshes → Cutting →  Cut** option from the menu.

4. Define a polygon by picking points in the 3D View.
5. Select an option from the 3D View context menu:

  - **Inner**: removes the faces that are (partially) inside the polygon.
  - **Outer**: removes the faces that are completely outside the polygon.
  - **Split**: removes the faces that are completely outside the polygon, and creates a new mesh object containing them.
  - **Cancel**: cancels the command.

Difference PolyTrim Mesh Mesh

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
