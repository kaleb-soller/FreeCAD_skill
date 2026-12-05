# Curves ParametricSolid
<!-- source: https://wiki.freecad.org/Curves_ParametricSolid | version: 26.3 | category: User_Documentation -->

ExtractSubshape PasteSVG Curves

| Curves ParametricSolid |
| Menu location |
|---|
| Misc. → Parametric solid |
| Workbenches |
|---|
| Curves |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Curves ParametricSolid** tool creates a parametric solid from selected faces.

A wing shape comprised of 4 faces before (left) and a single solid after the application of this tool (right)

## Usage

1. Select some faces in the 3D View, or some objects in the Tree View.
2. There are several ways to invoke the tool:

  - Press the Parametric solid button.
  - Select the **Misc. →  Parametric solid** option from the menu.

3. A **Solid** object is created, its status and according icon describe the result:

  -  Solid: The selected elements result in a closed shell and is recognized as a solid object.
  -  Shell: The selected elements result in an open shell.
  -  Compound: ...
  -  none: ...

4. Optionally edit the values in the Property View to add more surface elements or to display the open edges of surface shapes only (see Properties below).

## Notes

- This tool will try to build a solid from selected faces. If that is not possible, it falls back to a shell, then to a compound.
- If the created shape is a solid it can be used as any other solid in other workbenches (i.e. Part or PartDesign workbenches). It has volume and weight.

## Properties

### Data

Debug

- Data**ShowOpenEdges** (`Bool`): If the output shape is not a solid, this will output the open edges.

Solid

- Data**Faces** (`LinkSubList`): List of faces to build the solid.
- Data (ReadOnly)**ShapeStatus** (`String`): Status of the created shape.

ExtractSubshape PasteSVG Curves Curves

- Curves IsoCurve, Curves JoinCurve, Curves ParametricComb, Curves ParametricSolid, .................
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
