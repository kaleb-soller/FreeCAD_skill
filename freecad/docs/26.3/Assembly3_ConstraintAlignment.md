# Assembly3 ConstraintAlignment
<!-- source: https://wiki.freecad.org/Assembly3_ConstraintAlignment | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Locked Plane Coincidence Assembly3

| Assembly3 ConstraintAlignment |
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

This tool links two or more objects of an assembly and matches their orientations. The selected elements of each object or more precisely their implicit coordinate systems (ICSs) are used to position one object in relation to another.

Assuming the first object is already locked in place by the Lock constraint then the following objects are moved to positions where the x-y-planes of all ICSs are coplanar and the z-axes point in the same direction.

The offset of their z-axes and the angle between their x-axes (and y-axes as well) are not defined. Related to the first object the following objects can still move along the x- and y-direction and spin around the z-axis. This is leaving 3 degrees of freedom (DOFs) for each link unconstrained.

## Usage

1. Place two or more objects into an assembly.
2. Select one planar face element of each object.
3. Press the Alignment button.

Locked Plane Coincidence Assembly3 User documentation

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
