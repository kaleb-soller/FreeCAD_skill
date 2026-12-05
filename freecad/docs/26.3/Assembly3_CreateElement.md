# Assembly3 CreateElement
<!-- source: https://wiki.freecad.org/Assembly3_CreateElement | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Group objects Import from STEP Assembly3

| Assembly3 CreateElement |
| Menu location |
|---|
| Assembly3 → Create element |
| Workbenches |
|---|
| Assembly3 |
| Default shortcut |
|---|
| AE |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The Create element command creates new elements from selected objects.

It can be used to prepare **elements** before the use of constraints.
 This could come in handy to select e.g. hidden geometry. Once an object is represented by an element, it can easily be accessed by its assembly tree object.

(Usually elements are created from selected objects when a constraint command is applied on them)

## Usage

1. Select one or more objects of the boundary representation such as planar **faces**, straight **edges**, or **points**
2. There are several ways to invoke the command:

  - Press the Create element button.
  - Select the **Assembly3 →  Create element** option from the menu.
  - Use the keyboard shortcut A then E

3. (optional but recommended) Rename the elements by editing their **Label** properties.

Group objects Import from STEP Assembly3 User documentation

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
