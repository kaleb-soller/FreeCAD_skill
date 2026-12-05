# CurvedShapes InterpolatedMiddle
<!-- source: https://wiki.freecad.org/CurvedShapes_InterpolatedMiddle | version: 26.3 | category: User_Documentation -->

CurvedSegment SurfaceCut CurvedShapes

| CurvedShapes InterpolatedMiddle |
| Menu location |
|---|
| Curved Shapes → Interpolated Middle |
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

Interpolates a shape between two 2D curves. The interpolation can be used to form a surface or a solid.

Image of a simple FreeCAD project with two sketches using the InterpolatedMiddle command

## Usage

1. Select two sketches that shall be used.
2. There are several ways to invoke the command:

  - Press the Interpolated Middle button
  - Select the **Curved Shapes →  Interpolated Middle** option from the menu

## Notes

- Be aware of the draw order of lines in a sketch as it influences the result greatly.
- If you need a solid of the interpolation enable the "make Solid" property.

## Properties

Interpolated Middle

- Data**Interpolation Points**: TODO
- Data**Loft Max Degree**: TODO
- Data**Max Loft Size**: TODO
- Data**Normal Shape1**: TODO
- Data**Normal Shape2**: TODO
- Data**Shape1**: The first shape of the segment
- Data**Shape2**: The last shape of the segment
- Data**Twist**: TODO
- Data**Twist Reverse**: TODO
- Data**make Solid**: Creates a solid of the interpolation
- Data**make Surface**: Creates a surface of the interpolation

CurvedSegment SurfaceCut CurvedShapes User documentation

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
