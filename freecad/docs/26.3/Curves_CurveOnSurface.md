# Curves CurveOnSurface
<!-- source: https://wiki.freecad.org/Curves_CurveOnSurface | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ParametricComb ZebraTool Curves

| Curves CurveOnSurface |
| Menu location |
|---|
| Curves → CurveOnSurface |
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

The **Curves CurveOnSurface** tool projects a curve on a face and optionally creates a normal or binormal face.

## Usage

1. Select a curve and a support face.
2. There are several ways to invoke the tool:

  - Press the CurveOnSurface button.
  - Select the **Curves →  CurveOnSurface** option from the menu.

3. A **CurveOnSurface** object is created.
4. Optionally edit the values in the Property View to add a normal or binormal face and adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **CurveOnSurface** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Curve On Surface

- Data**Closed** (`Bool`): Close the curve.
- Data**Face** (`LinkSub`): Support face.
- Data**Face Width** (`Distance`): Width of the output face.
- Data**Input Edge** (`LinkSub`): Input edge.
- Data**Output** (`Enumeration`): Output type.

  - `Curve only` (default): Only a curve projected on the selected face is created
  - `Normal face`: A curve, and a face along the curve and also normal to the selected face is created.
  - `Binormal face`: A curve and a face along the curve and also tangent to the selected face is created.

- Data**Reverse** (`Bool`): Reverses the parametric orientation of the curve.
- Data**Samples** (`Integer`): Number of samples.
- Data**Symmetric** (`Bool`): Face symmetric across curve.
- Data**Tolerance** (`Float`): Tolerance.

Orientation

- Data**Reverse Binormal** (`Bool`): Reverse binormal.
- Data**Reverse Normal** (`Bool`): Reverse normal.
- Data**Reverse Tangent** (`Bool`): Reverse tangent.

ParametricComb ZebraTool Curves Curves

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
