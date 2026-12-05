# Assembly CreateJointRackPinion
<!-- source: https://wiki.freecad.org/Assembly_CreateJointRackPinion | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CreateJointAngle CreateJointScrew Assembly

| Assembly CreateJointRackPinion |
| Menu location |
|---|
| Assembly → Rack and Pinion Joint |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| Q |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointRackPinion tool creates a rack and pinion joint that couples the translation of a part of a slider joint and the rotation of a part of a revolute joint.

## Usage

1. Optionally select two geometric entities of two different parts that have previously been used to define a Slider joint and a Revolute joint.
2. There are several ways to invoke the tool:

  - Press the Rack and Pinion Joint button.
  - Select the **Assembly →  Rack and Pinion Joint** option from the menu.
  - Use the keyboard shortcut: Q.

3. The **Joint** dialog opens in the task panel listing the pre-selected entities.
4. For further steps see Assembly CreateJointFixed.

## Notes

- Pitch radius refers to the pitch circle of the pinion. It is stored in the Data**Distance** property and is the basis to calculate the ratio between rotation and translation.

## Properties

See also: Property View.

A **RackPinion** object is derived from an App FeaturePython object and inherits all its properties. See Assembly CreateJointFixed for additional properties.

CreateJointAngle CreateJointScrew Assembly Assembly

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
