# Curves Interpolate
<!-- source: https://wiki.freecad.org/Curves_Interpolate | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Approximate ParametricBlendCurve Curves

| Curves Interpolate |
| Menu location |
|---|
| Curves → Interpolate |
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

The **Curves Interpolate** tool interpolates points with a B-spline curve.

Unlike the Curves Approximate tool, which aims to create as smooth a curve as possible by deviating from the points up to an approximation distance, it aims to generate a curve passing through all points.

## Usage

1. Select several vertices or one object containing at least 2 vertices.
2. There are several ways to invoke the tool:

  - Press the Interpolate button.
  - Select the **Curves →  Interpolate** option from the menu.

3. An **Interpolation_Curve** object is created.

## Properties

See also: Property View.

An **Interpolation_Curve** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

General

- Data**CustomTangents** (`Bool`): User specified tangents.
- Data (Hidden)**DetectAligned** (`Bool`): interpolate 3 aligned points with a line.
- Data**Periodic** (`Bool`): Set the curve closed.
- Data (Hidden)**PointList** (`LinkSubList`): Point list to interpolate.
- Data**Polygonal** (`Bool`): interpolate with a degree 1 polygonal curve.
- Data**Source** (`Link`): Source object that provides points to interpolate.
- Data**StartOffset** (`Integer`): Offset the start index of the point list.
- Data**TangentFlags** (`BoolList`): Activation flag of tangents.
- Data**Tangents** (`VectorList`): Tangents at interpolated points.
- Data**Tolerance** (`Float`): Interpolation tolerance.

Parameters

- Data (Hidden)**Parameters** (`FloatList`): Parameters of interpolated points.
- Data**Parametrization** (`Enumeration`): Parametrization type.

  - `ChordLength` (default): ...
  - `Centripetal`: ...
  - `Uniform`: ...
  - `Custom`: ...

- Data**WireOutput** (`Bool`): outputs a wire or a single edge.

Spiral

- Data**FaceSupport** (`LinkSub`): Face support of the spiral.
- Data**UTurns** (`Integer`): Number of turns between 2 points, in U direction.
- Data**VTurns** (`Integer`): Number of turns between 2 points, in V direction.

Approximate ParametricBlendCurve Curves Curves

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
