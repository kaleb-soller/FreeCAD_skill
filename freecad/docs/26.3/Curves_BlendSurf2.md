# Curves BlendSurf2
<!-- source: https://wiki.freecad.org/Curves_BlendSurf2 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. MultiLoft BlendSolid Curves

| Curves BlendSurf2 |
| Menu location |
|---|
| Surfaces → BlendSurface |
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

The **Curves BlendSurf2** tool creates a surface between two edges with some continuity with their support faces.

## Usage

1. Select four sub shapes:

  - The **first edge** and the related **first face**
  - The **second edge** and the related **second face**

2. There are several ways to invoke the tool:

  - Press the BlendSurface button.
  - Select the **Surfaces →  BlendSurface** option from the menu.

3. A **Blend_Surface** object is created.
4. Optionally edit the values in the Property View to choose a different auto scale method and adjust the related properties (see Properties below).

## Notes

It seems like this tool currently lacks options to reverse the directions of the blend surface's start and end tangents. However, a workaround exists. By setting the Data**Auto Scale** property to `Manual`, a user can gain access to the Data**Scale1** and Data**Scale2** values. Multiplying all values in Data**Scale1** and/or Data**Scale2** by -1 will reverse the tangency at the start and/or end surfaces. This isn't always enough to fix all issues with some surfaces, but it does correct the tangency direction successfully.

## Properties

See also: Property View.

A **Blend_Surface** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Samples** (`Integer`): Number of samples to generate surface.
- Data**Sources** (`LinkSubList`): Edges and support faces.

Continuity

- Data**Continuity1** (`Integer`): Continuity level with face of edge 1.
- Data**Continuity2** (`Integer`): Continuity level with face of edge 2.

Scale

- Data**Auto Scale** (`Enumeration`): Compute scale values to get regular poles, or minimal curvature.

  - `RegularPoles` (default): ...
  - `MinimizeCurvature`: ...
  - `Manual`: Scale values' sign sets tangency direction.

- Data**Scale1** (`FloatList`): Scale values along edge 1.
- Data**Scale2** (`FloatList`): Scale values along edge 2.
- Data**Scale Samples** (`Integer`): Number of samples for auto scaling.

MultiLoft BlendSolid Curves Curves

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
