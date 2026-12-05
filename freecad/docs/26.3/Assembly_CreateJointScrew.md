# Assembly CreateJointScrew
<!-- source: https://wiki.freecad.org/Assembly_CreateJointScrew | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CreateJointRackPinion CreateJointGears Assembly

| Assembly CreateJointScrew |
| Menu location |
|---|
| Assembly → Screw Joint |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| W |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointScrew tool creates a screw joint (helical joint) that couples the translation of a part of a slider joint and the rotation of a part of a revolute joint. In connection with the already existing joints this joint can be used to simulate a lead screw gear.

## Usage

1. Optionally select two geometric entities of two different shapes that have previously been used to define a Slider joint and a Revolute joint.
2. There are several ways to invoke the tool:

  - Press the Screw Joint button.
  - Select the **Assembly →  Screw Joint** option from the menu.
  - Use the keyboard shortcut: W.

3. The **Joint** dialog opens in the task panel listing the pre-selected entities.
4. For further steps see Assembly CreateJointFixed.

## Notes

- Pitch radius refers to the pitch of a (lead) screw. It is stored in Data**Distance** and defines the translation per one turn of the screw.

## Properties

See also: Property View.

A **Screw** object is derived from an App FeaturePython object and inherits all its properties. See Assembly CreateJointFixed for additional properties.

CreateJointRackPinion CreateJointGears Assembly Assembly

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
