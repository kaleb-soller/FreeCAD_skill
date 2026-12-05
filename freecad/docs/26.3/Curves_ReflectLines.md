# Curves ReflectLines
<!-- source: https://wiki.freecad.org/Curves_ReflectLines | version: 26.3 | category: User_Documentation -->

CompressionSpring MultiLoft Curves

| Curves ReflectLines |
| Menu location |
|---|
| Surfaces → Reflect Lines |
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

The **Curves ReflectLines** tool creates the reflect lines on a shape, according to a view direction.

## Usage

1. Select an object.
2. There are several ways to invoke the tool:

  - Press the Reflect Lines button.
  - Select the **Surfaces →  Reflect Lines** option from the menu.

3. If the selected object is not a **ReflectLines** object a **ReflectLines** object is created.
4. The view direction of the ReflectLines object will be set according to the current camera direction.
5. Optionally edit the values in the Property View to choose the lines to be created, and where they are placed and also adjust the related properties (see Properties below).

## Notes

- If the Data**On Shape** property is `true`, the lines will be ON the input shape (Data**View Pos** and Data**Up Dir** properties won't be used).
Otherwise, lines will be on the XY plane.
- If the View**TrackCamera** property is `true`, the view direction will keep updating upon camera movements.

## Properties

See also: Property View.

A **ReflectLines** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### View

AutoView

- View**TrackCamera** (`Bool`): Track camera movements.

### Data

Cleaning Options

- Data (Hidden)**Cleaning Tolerance** (`Quantity`): Cleaning Tolerance for duplicate detection.
- Data**Remove Duplicates** (`Bool`): Remove duplicate edges.
- Data (Hidden)**Samples** (`Integer`): Number of edge samples.

Edge Type

- Data**Iso Line** (`Bool`): Isoparametric lines.
- Data**Out Line** (`Bool`): Outline silhouette lines.
- Data**Rg1 Line** (`Bool`): smooth edge of G1-continuity between two surfaces.
- Data**RgN Line** (`Bool`): sewn edge of CN-continuity on one surface.
- Data**Sharp** (`Bool`): sharp edge (of C0-continuity).

Reflect Lines

- Data**Indiv Faces** (`LinkSubList`): Individual faces.
- Data**On Shape** (`Bool`): Output on-shape 3D lines.
- Data**Source** (`Link`): Source object.
- Data (Hidden)**Up Dir** (`Vector`): Up direction.
- Data**View Dir** (`Vector`): View direction.
- Data (Hidden)**View Pos** (`Vector`): View position.
- Data**Visible** (`Bool`): Generate the visible lines, or the hidden lines.

CompressionSpring MultiLoft Curves Curves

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
