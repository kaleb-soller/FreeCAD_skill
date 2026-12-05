# Curves BlendSolid
<!-- source: https://wiki.freecad.org/Curves_BlendSolid | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. BlendSurface FlattenFace Curves

| Curves BlendSolid |
| Menu location |
|---|
| Surfaces → BlendSolid |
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

The **Curves BlendSolid** tool creates a solid between two edges with some continuity with their support shapes.

## Usage

1. Select two faces of different solids.
2. There are several ways to invoke the tool:

  - Press the BlendSolid button.
  - Select the **Surfaces →  BlendSolid** option from the menu.

3. A **Blend_Solid** object is created.
4. Optionally edit the values in the Property View to choose a different auto scale method and adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **Blend_Solid** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Sources** (`LinkSubList`): Faces to join.

Continuity

- Data**Continuity1** (`Integer`): Continuity order G... with shape 1.
- Data**Continuity2** (`Integer`): Continuity order G... with shape 2.

Scale

- Data**Auto Scale** (`Enumeration`): Compute scale values to get regular poles, or minimal curvature.

  - `RegularPoles` (default): ...
  - `MinimizeCurvature`: ...
  - `Manual`: ...

- Data**Scale1** (`FloatList`): Scale values along face 1.
- Data**Scale2** (`FloatList`): Scale values along face 2.
- Data**Scale Samples** (`Integer`): Number of samples for auto scaling.

Settings

- Data**Fuse** (`Bool`): Fuse the 3 solids together.
- Data**Samples** (`Integer`): Number of samples to generate each surface.

Status

- Data**Shape Type** (`String`): Status of the created shape.

BlendSurface FlattenFace Curves Curves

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
