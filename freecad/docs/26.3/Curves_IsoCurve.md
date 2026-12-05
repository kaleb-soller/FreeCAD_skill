# Curves IsoCurve
<!-- source: https://wiki.freecad.org/Curves_IsoCurve | version: 26.3 | category: User_Documentation -->

TrimFace SketchOnSurface Curves

| Curves IsoCurve |
| Menu location |
|---|
| Surfaces → IsoCurve |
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
| Curves JoinCurves |
|  |

## Description

The **Curves IsoCurve** tool applies a UV oriented lattice onto selected surfaces.

Above: shows the surface before (left) and after (right) applying the tool

## Usage

1. Select one or more faces in the 3D View.
2. There are several ways to invoke the tool:

  - Press the IsoCurve button.
  - Select the **Surfaces →  IsoCurve** option from the menu.

3. A **IsoCurve** object is created for each selected face, applying a UV oriented lattice on each face.
4. Optionally edit the values in the Property View to change the numbers of iso curves along U and V directions and adjust the related properties (see Properties below).

## Notes

- Curves can be extracted as a subelement (e.g: with Curves JoinCurves) for others uses or just to help to visualize the shape.

## Properties

See also: Property View.

A **IsoCurve** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Iso Curve

- Data**Face** (`LinkSub`): Input face.
- Data**Mode** (`Enumeration`): Number of IsoCurves.

  - `Multi` (default): ...
  - `Single`: ...

- Data**Number U** (`Integer`): Number of IsoCurves in U direction.
- Data**Number V** (`Integer`): Number of IsoCurves in V direction.
- Data**Orientation** (`Enumeration`): Curve Orientation.

  - `U` (default): ...
  - `V`: ...

- Data**Parameter** (`Float`): IsoCurve parameter.

TrimFace SketchOnSurface Curves Curves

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
