# Assembly3 LockMover
<!-- source: https://wiki.freecad.org/Assembly3_LockMover | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Quick move Toggle part visibility Assembly3

| Assembly3 LockMover |
| Menu location |
|---|
| Assembly3 → Lock mover |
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

The Lock mover command is a toggle that prevents parts from being moved if they are fixed with a Locked constraint.

When activated, none of the mover commands Move part, Axial move, or Quick move can be selected as long as the current selection contains a fixed object. This seems not to apply to 2D geometry (see Notes).

## Usage

1. Activate the **Lock mover** command using one of the following:

  - The Lock mover button.
  - The **Assembly3 →  Lock mover** menu option.

## Notes

Selected **2D geometry**, such as Draft lines, arcs, and circles, fixed with the Locked constraint does not deactivate the mover tools. While circles and arcs still keep their position when a mover is applied to them, lines can be relocated and tilted.

Quick move Toggle part visibility Assembly3 User documentation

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
