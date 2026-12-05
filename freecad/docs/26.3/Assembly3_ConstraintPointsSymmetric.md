# Assembly3 ConstraintPointsSymmetric
<!-- source: https://wiki.freecad.org/Assembly3_ConstraintPointsSymmetric | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Equal angle Symmetric horizontal Assembly3

| Assembly3 ConstraintPointsSymmetric |
| Menu location |
|---|
| *None* |
| Workbenches |
|---|
| Assembly3 |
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

This tool builds a link between two or three objects of an assembly and positions two point elements symmetrically to a planar face element or a plane . The selected elements of each object or more precisely their implicit coordinate systems (ICS) are used to position the objects to each other.

Based on the planar element's ICS both point elements have identical x- and y-coordinates and the same z-offset in opposite directions.

## Usage

1. Place two objects into an assembly
2. Select two point elements of one object
3. Select a planar element of the other object
4. Press the Points symmetric button.

Or

1. Place three objects into an assembly
2. Select one point element of the first two objects
3. Select a planar element of the third object
4. Press the Points symmetric button.

Equal angle Symmetric horizontal Assembly3 User documentation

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
