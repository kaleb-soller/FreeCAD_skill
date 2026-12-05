# Curves SegmentSurface
<!-- source: https://wiki.freecad.org/Curves_SegmentSurface | version: 26.3 | category: User_Documentation -->

GordonSurface CompressionSpring Curves

| Curves SegmentSurface |
| Menu location |
|---|
| Surfaces → Segment surface |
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

The **Curves SegmentSurface** tool allows to segment a surface on isocurves.

## Usage

1. Select a face in the 3D View.
2. There are several ways to invoke the tool:

  - Press the Segment surface button.
  - Select the **Surfaces →  Segment surface** option from the menu.

3. A **Segment_Surface** object is created.
4. Optionally edit the values in the Property View to adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **Segment_Surface** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Option** (`Enumeration`): Option list.

  - `Custom` (default): ...
  - `Auto`: ...

- Data**Source** (`LinkSub`): Initial Face.

Option Auto

- Data**Direction** (`Enumeration`): Segmenting direction.

  - `U` (default): ...
  - `V`: ...
  - `Both`: ...

UDirection

- Data**Knots U** (`FloatList`): Splitting parameters in U direction.
- Data**Knots UProvider** (`Link`): Object generating normalized parameters in U direction.
- Data**Number U** (`Integer`): Split the U parameter range in the given number of segments.

VDirection

- Data**Knots V** (`FloatList`): Splitting parameters in V direction.
- Data**Knots VProvider** (`Link`): Object generating normalized parameters in V direction.
- Data**Number V** (`Integer`): Split the V parameter range in the given number of segments.

GordonSurface CompressionSpring Curves Curves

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
