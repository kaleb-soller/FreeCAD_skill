# Assembly CreateJointGears
<!-- source: https://wiki.freecad.org/Assembly_CreateJointGears | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CreateJointScrew CreateJointBelt Assembly

| Assembly CreateJointGears |
| Menu location |
|---|
| Assembly → Gears/Belt Joint → Gears Joint |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointGears tool creates a gears joint that couples the rotation of two parts of two different revolute joints. In connection with the already existing joints this joint can be used to simulate spur gears, bevel gears, crown gears, friction wheel gears, etc.

## Usage

1. Optionally select two geometric entities of two different parts that have previously been used to define two Revolute joints.
2. There are several ways to invoke the tool:

  - Press the Gears Joint button.
  - Select the **Assembly → Gears/Belt Joint →  Gears Joint** option from the menu.

3. The **Joint** dialog opens in the task panel listing the pre-selected entities.
4. For further steps see Assembly CreateJointFixed.

## Notes

- Radius1 and Radius2 refer to the pitch circle of gears or the outer diameter of friction wheels. They store their values in the Data**Distance** and Data**Distance2** properties and they define the ratio between both rotations.
- Since the values of both radii have no influence on the distance between the rotation axes and the units are canceled anyway you may consider to enter diameter values, or the number of teeth (no need to find the pitch diameter of bevel gears then) for both radii.
- Use the same value for both radii to connect both ends of a flexible shaft (if the rotations don't match, either reverse one Revolute joint or use the Belt joint instead of this one).

## Properties

See also: Property View.

A **Gears** object is derived from an App FeaturePython object and inherits all its properties. See Assembly CreateJointFixed for additional properties.

CreateJointScrew CreateJointBelt Assembly Assembly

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
