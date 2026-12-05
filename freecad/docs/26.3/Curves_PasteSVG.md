# Curves PasteSVG
<!-- source: https://wiki.freecad.org/Curves_PasteSVG | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ParametricSolid ToConsole Curves

| Curves PasteSVG |
| Menu location |
|---|
| Misc. → Paste SVG |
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

The **Curves PasteSVG** tool pastes the SVG content of the clipboard into the 3D View.

## Usage

1. Copy the desired SVG content (code) to the clipboard.
2. There are several ways to invoke the tool:

  - Press the Paste SVG button.
  - Select the **Misc. →  Paste SVG** option from the menu.

3. For each recognized SVG element a separate object is created.

## Notes

A sample file result:

- 1 rect → 1 Rectangle object
- 1 circle → 1 Circle object
- 5 path → 6 Path objects (one path split in two at the second **m** command)
- 4 text → 12 Text objects (the first of of each triplet contains the text position, the next contains the text string, and the last one ?)

Rectangle and Circle are filled and visible, Paths are visible but nothing is displayed for any Text object.
 What is a use case for these objects?

## Properties

These objects have no additional properties.

ParametricSolid ToConsole Curves Curves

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
