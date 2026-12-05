# Assembly CreateJointDistance
<!-- source: https://wiki.freecad.org/Assembly_CreateJointDistance | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CreateJointBall CreateJointParallel Assembly

| Assembly CreateJointDistance |
| Menu location |
|---|
| Assembly → Distance Joint |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| D |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointDistance tool creates a distance joint between two selected parts, fixing the distance between both parts.

## Usage

1. Optionally select two geometric entities of two different shapes. Other selections will be rejected.
2. There are several ways to invoke the tool:

  - Press the Distance Joint button.
  - Select the **Assembly →  Distance Joint** option from the menu.
  - Use the keyboard shortcut: D.

3. The **Joint** dialog opens in the task panel listing the pre-selected entities.
4. For further steps see Assembly CreateJointFixed.

## Notes

Tool tip says a distance of 0 results in a co-planar joint between the selected planar elements, or a tangent joint between a cylindrical and a planar element. Neither seems to work in weekly build 0.22.-.37645.

## Properties

See also: Property View.

A **Distance** object is derived from an App FeaturePython object and inherits all its properties. See Assembly CreateJointFixed for additional properties.

CreateJointBall CreateJointParallel Assembly Assembly

- **Assembly:** New Assembly, Component, New Part, Solve Assembly, Exploded View, Simulation, Bill of Materials

---

- **Joints:** Toggle Grounded, Fixed Joint, Revolute Joint, Cylindrical Joint, Slider Joint, Ball Joint, Distance Joint, Parallel Joint, Perpendicular Joint, Angle Joint, Rack and Pinion Joint, Screw Joint, Gears Joint, Belt Joint

---

- **Preferences:** Preferences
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
