# CurvedShapes SurfaceCut
<!-- source: https://wiki.freecad.org/CurvedShapes_SurfaceCut | version: 26.3 | category: User_Documentation -->

InterpolatedMiddle CurvedShapes

| CurvedShapes SurfaceCut |
| Menu location |
|---|
| Curved Shapes → Surface Cut |
| Workbenches |
|---|
| CurvedShapes |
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

Cuts through a surface and makes the crossection available. Normal vector and position can be freely chosen to get the desired cut.

This command is similar to Part CrossSections, but it is fully parametric and has an option to reduce the complexity of the output curve. It tries to remove overlapping edges.

Image of a simple FreeCAD project with two sketches using the SurfaceCut command on a surface

## Usage

1. Select the surface to cut through
2. There are several ways to invoke the command:

  - Press the Surface Cut button
  - Select the **Curved Shapes →  Surface Cut** option from the menu

## Properties

Surface Cut

- Data**Face**: Set to true if the cut should be a face instead of a cross section
- Data**Normal**: The normal vector of the resulting face
- Data**Position**: Position of the cut origin
- Data**Simplify**: Parameter to simplify cut edges
- Data**Surfaces**: The surface(s) to cut through

InterpolatedMiddle CurvedShapes User documentation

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
