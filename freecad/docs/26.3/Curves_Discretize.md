# Curves Discretize
<!-- source: https://wiki.freecad.org/Curves_Discretize | version: 26.3 | category: User_Documentation -->

SplitCurve Approximate Curves

| Curves Discretize |
| Menu location |
|---|
| Curves → Discretize |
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

The **Curves Discretize** tool discretizes an edge or a wire and therefore creates a set of points along the edge/wire according to a chosen discretization method.

## Usage

1. Select one or more edges in the 3D View.
2. There are several ways to invoke the tool:

  - Press the Discretize button.
  - Select the **Curves →  Discretize** option from the menu.

3. A **Discretized_Edge** object is created for each selected edge.
4. Optionally edit the values in the Property View to choose a different discretization method and adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **Discretized_Edge** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Discretized

- Data**Edge** (`LinkSub`): Input edge.
- Data**Point** (`VectorList`): Lists the output points.
- Data**Target** (`Enumeration`): Tool target.

  - `SingleEdge` (default): Discretizes the selected edge only.
  - `Wire`: Discretizes the whole wire the edge belongs to.

Method

- Data**Algorithm** (`Enumeration`): Discretization method.

  - `Number` (default): A number of points that are evenly distributed along the selected edge/wire.
  - `QuasiNumber`: ...
  - `Distance`: All points are placed at the same distance to their neighbors apart from the last pair.
  - `Deflection`: ...
  - `QuasiDeflection`: ...
  - `Angular-Curvature`: ...

- Data**Angular** (`Float`): Angular value for Angular-Curvature Algorithm.
- Data**Curvature** (`Float`): Curvature value for Angular-Curvature Algorithm.
- Data**Deflection** (`Float`): Distance for deflection Algorithm.
- Data**Distance** (`Float`): Distance between edge points.
- Data**Minimum** (`Integer`): Minimum number of points.
- Data**Number** (`Integer`): Number of edge points.

Output

- Data**Normalized Parameters** (`FloatList`): Normalized parameters list.

Parameters

- Data**Parameter First** (`Float`): Start parameter.
- Data**Parameter Last** (`Float`): End parameter.

## Scripting
SplitCurve Approximate Curves Curves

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
