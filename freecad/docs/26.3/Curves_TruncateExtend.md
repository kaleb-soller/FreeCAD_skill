# Curves TruncateExtend
<!-- source: https://wiki.freecad.org/Curves_TruncateExtend | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. DraftAnalysis WaterlineCurves Curves

| Curves TruncateExtend |
| Menu location |
|---|
| Surfaces → Truncate Extend |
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

The **Curves TruncateExtend** tool cuts a shape and truncates or extends it by a given distance.

## Usage

1. Select a shape and a plane or only a plane in a PartDesign body.
2. There are several ways to invoke the tool:

  - Press the Truncate Extend button.
  - Select the **Surfaces →  Truncate Extend** option from the menu.

3. A **Truncated_Extend** object is created.

## Properties

See also: Property View.

A **Truncated_Extend** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Input Objects

- Data**Cutter** (`Link`): The planar object that cuts the Source object
- Data**Source** (`Link`): The object that will be truncated or extended

Settings

- Data**Distance** (`Distance`): The distance to truncate (if negative) or extend (if positive)
- Data**Refine** (`Bool`): Refine shape (clean up redundant edges)
- Data**Reverse** (`Bool`): Reverse cutter plane normal

DraftAnalysis WaterlineCurves Curves Curves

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
