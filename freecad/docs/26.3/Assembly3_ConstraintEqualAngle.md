# Assembly3 ConstraintEqualAngle
<!-- source: https://wiki.freecad.org/Assembly3_ConstraintEqualAngle | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Point distance Points symmetric Assembly3

| Assembly3 ConstraintEqualAngle |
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

This tool builds a link between two objects of an assembly and fixes one angle between them in relation to another angle's value. The selected elements of each object or more precisely their implicit coordinate systems (ICS) are used to position one object to another.

It can handle 3D line elements and planar face elements as well as 2D line elements within a work plane.

The line directions as well as the face normals are represented by each ICS's z-axis and so it actually fixes the angle between both elements' z-axes (on basis of another angle between two z-axes).

## Usage

1. Place two objects into an assembly
2. Select one line element or one planar face element of each object
3. Select two more line or one planar face elements to extract the value of the angle between them
4. Press the Equal angle button.

: In addition the "Flip element" function of the elements properties panel may be needed if ICSs are not orientated as expected.

Point distance Points symmetric Assembly3 User documentation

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
