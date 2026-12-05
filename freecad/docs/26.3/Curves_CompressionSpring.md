# Curves CompressionSpring
<!-- source: https://wiki.freecad.org/Curves_CompressionSpring | version: 26.3 | category: User_Documentation -->

SegmentSurface ReflectLines Curves

| Curves CompressionSpring |
| Menu location |
|---|
| Surfaces → Compression Spring |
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

The **Curves CompressionSpring** tool creates a compression spring.

## Usage

1. There are several ways to invoke the tool:

  - Press the Compression Spring button.
  - Select the **Surfaces →  Compression Spring** option from the menu.

2. A **CompSpring** object is created showing the spine (wire) only.
3. Optionally edit the values in the Property View to display the solid shape and adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **CompSpring** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Comp Spring

- Data**Diameter** (`Float`): Diameter of the spring.
- Data**Length** (`Float`): Spring Length.
- Data**Reverse Helix** (`Bool`): Left hand if true.
- Data**Turns** (`Integer`): Number of turns.
- Data**Wire Diameter** (`Float`): Diameter of the spring wire.

Setting

- Data**Flatness** (`Integer`): Flatness of spring extremities from 0 to 4.
- Data**Wire Output** (`Bool`): Output a wire shape.

SegmentSurface ReflectLines Curves Curves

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
