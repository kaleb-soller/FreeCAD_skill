# Curves JoinCurve
<!-- source: https://wiki.freecad.org/Curves_JoinCurve | version: 26.3 | category: User_Documentation -->

ExtendCurve SplitCurve Curves

| Curves JoinCurve |
| Menu location |
|---|
| Curves → joinCurves |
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

The **Curves JoinCurve** tool joins selected edges into a B-spline curve.

## Usage

1. Select one or more edges in 3D View.
2. There are several ways to invoke the tool:

  - Press the joinCurves button.
  - Select the **Curves →  joinCurves** option from the menu..

3. A **JoinCurve** object is created.
4. Optionally edit the values in the Property View to select a different parametrization method and adjust the related properties (see Properties below).

## Notes

- Edges of a shape, or edges selected from a sketch are accepted and must be added in a consecutive order.
- The result is a single continuous B-spline.

## Properties

See also: Property View.

A **JoinCurve** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

InputSources

- Data**Base** (`Link`): Join all the edges of this base object.
- Data**Edges** (`LinkSubList`): List of edges to join.

Join

- Data**CornerBreak** (`Bool`): Break on sharp corners.
- Data**ForceClosed** (`Bool`): Force closed curve.
- Data**ForceContact** (`Bool`): Force connection of edges.
- Data**Reverse** (`Bool`): Reverse the output curve.
- Data**StartOffset** (`Integer`): Set the start point of closed curve.
- Data**Tolerance** (`Float`): Tolerance.

ShapeApproximation

- Data**Active** (`Bool`): Use approximation.
- Data (Hidden)**ApproxTolerance** (`Float`): Approximation tolerance.
- Data (Hidden)**Continuity** (`Enumeration`): Desired continuity of the curve. (`C0`, `C1`, `G1`, `C2`, `G2`, `C3` (default), `CN`)
- Data (Hidden)**DegreeMax** (`Integer`): Maximum degree of the curve.
- Data (Hidden)**DegreeMin** (`Integer`): Minimum degree of the curve.
- Data**ExtensionProxy** (`PythonObject`): Proxy object of the approximation extension.
- Data (Hidden)**Parametrization** (`Enumeration`): Parametrization type.

  - `ChordLength`: ...
  - `Centripetal`: ...
  - `Uniform`: ...

- Data (Hidden)**Samples** (`Integer`): Number of samples.

ExtendCurve SplitCurve Curves Curves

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
