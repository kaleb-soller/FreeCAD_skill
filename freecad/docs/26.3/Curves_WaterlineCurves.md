# Curves WaterlineCurves
<!-- source: https://wiki.freecad.org/Curves_WaterlineCurves | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. TruncateExtend GeomInfo Curves

| Curves WaterlineCurves |
| Menu location |
|---|
| Surfaces → WaterLine |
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

The **Curves WaterlineCurves** tool creates waterline curves on selected faces.

## Usage

1. Select one or more faces and/or objects.
2. There are several ways to invoke the tool:

  - Press the WaterLine button.
  - Select the **Surfaces →  WaterLine** option from the menu.

3. One collective **Waterline** object is created.
4. Optionally edit the values in the Property View to change the number of waterlines and adjust their orientation (see Properties below).

## Properties

See also: Property View.

A **Waterline** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Settings

- Data**Direction** (`Vector`): Axis of the cutting planes
- Data**Number** (`Integer`): The number of waterlines

Source

- Data**Source** (`LinkSubList`): The source face or object

TruncateExtend GeomInfo Curves Curves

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
