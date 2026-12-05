# Assembly CreateJointRigidGroup
<!-- source: https://wiki.freecad.org/Assembly_CreateJointRigidGroup | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute.

ToggleGrounded CreateJointFixed Assembly

| Assembly CreateJointRigidGroup |
| Menu location |
|---|
| Assembly → Create Rigid Group |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| O |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointRigidGroup tool creates a rigid group that permanently locks the selected components together.

## Usage

1. Make sure that an assembly is active.
2. Select components to be grouped.
3. There are several ways to invoke the tool:

  - Press the Create Rigid Group button.
  - Select the **Assembly →  Create Rigid Group** option from the menu.
  - Use the keyboard shortcut: O.

4. A **RigidGroupJoint** object is added to the Joints container.

## Notes

RigidGroupJoint objects are permanently inactive (grayed out) ignoring the Visibility property.

## Properties

See also: Property View.

A **RigidGroupJoint** object is derived from an App FeaturePython object and inherits all its properties. It also has the following additional properties:

#### Data

Rigid Group

- Data**Objects To Rigid Group** (`LinkList`): List of references to components to group together.
- Data**Rigid Placements** (`PlacementList`): Relative placements for restore.

ToggleGrounded CreateJointFixed Assembly Assembly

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
