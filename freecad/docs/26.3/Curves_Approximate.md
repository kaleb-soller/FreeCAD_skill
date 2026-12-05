# Curves Approximate
<!-- source: https://wiki.freecad.org/Curves_Approximate | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Discretize Interpolate Curves

| Curves Approximate |
| Menu location |
|---|
| Curves → Approximate |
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

The **Curves Approximate** tool approximates points to NURBS curve or surface.

Unlike the Curves Interpolate tool, which aims to generate a curve passing through all points, it aims to create a smoother curve by passing within a specified approximation distance of the points.

## Usage

1. Select one or more objects that contain at least two vertices each.
2. There are several ways to invoke the tool:

  - Press the Approximate button.
  - Select the **Curves →  Approximate** option from the menu.

3. An **Approximation_Curve** object is created for each selected object.
4. Optionally edit the values in the Property View to choose a different approximation method and parametrization type and also adjust the related properties (see Properties below).

## Properties

See also: Property View.

An **Approximation_Curve** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Approximate

- Data**Point Object** (`Link`): Object containing the points to approximate.

General

- Data**Approx Tolerance** (`Float`): Approximation tolerance.
- Data**Clamp Ends Tolerance** (`Bool`): Clamps endpoints.
- Data**Closed** (`Bool`): Forces a closed curve.
- Data**Continuity** (`Enumeration`): Desired continuity on the curve.
- Data**Degree Max** (`Integer`): Maximum degree of the curve.
- Data** Degree Min** (`Integer`): Minimum degree of the curve.
- Data**Method** (`Enumeration`): Approximation method.

  - `Parametrization` (default): ...
  - `Smoothing Algorithm`: ...

Parameters

- Data**Curvature Weight** (`FloatConstraint`): Weight of curve curvature for smoothing algorithm.
- Data**Length Weight** (`FloatConstraint`): Weight of curve length for smoothing algorithm.
- Data** Parametrization ** (`Enumeration`): Parametrization type.

  - `ChordLength` (default): ...
  - `Centripetal`: ...
  - `Uniform`: ...
  - `Curvilinear`: ...

- Data**Torsion Weight** (`FloatConstraint`): Weight of curve torsion for smoothing algorithm.

Range

- Data**First Index** (`Integer`): Index of first point.
- Data**Last Index** (`Integer`): Index of last point (-1 to ignore).
- Data**Start Offset** (`Integer`): For closed curves, allows to choose the location of the join point.

Discretize Interpolate Curves Curves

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
