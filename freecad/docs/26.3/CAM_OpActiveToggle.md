# CAM OpActiveToggle
<!-- source: https://wiki.freecad.org/CAM_OpActiveToggle | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. SelectLoop ToolBitLibraryOpen CAM

| CAM OpActiveToggle |
| Menu location |
|---|
| CAM → Toggle Operation |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| PX |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The CAM OpActiveToggle command toggles the Data**Active** property of a selected CAM operation.

If this property is set to `false`, the operation is treated as inactive. Its path is not shown in the 3D View, and it is ignored by commands such as CAM Inspect and CAM Post.

## Usage

1. Select an operation in the **Operations** group belonging to a Job. A deactivated operation can be recognized by its grayed out label and icon.
2. There are several ways to invoke the command:

  - Press the Toggle Operation button.
  - Select the **CAM →  Toggle Operation** option from the menu.
  - Use the keyboard shortcut: P then X.

3. The result depends on the selected operation:

  - If you have selected an active operation the command deactivates it:

    - The operation icon is replaced with the command icon: .
    - The operation icon and label are grayed out.
    - The paths generated from the operation disappear from the 3D View.
    - When using the CAM Inspect command or the CAM Post command, the operation's G-code is not provided.
    - If the operation has dressups, they are also shown in an inactive state in the Tree View.

  - If you have selected a deactivated operation the command activates it:

    - The operation icon is replaced with that belonging to the operation.
    - The operation icon and label are no longer grayed out.
    - The paths generated from the operation are recomputed and displayed in the 3D View.
    - When using the CAM Inspect command or the CAM Post command, the operation's G-code is provided again.

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
# Place code example here.

```

SelectLoop ToolBitLibraryOpen CAM CAM

- **Project Commands:** New Job, Work Plane, Sanity Check, Post Process, Post Process Selected, Export Template

---

- **Tool Commands:** CAM Simulator, Legacy CAM Simulator, Inspect Toolpath, Finish Selecting Loop, Toggle Operation, ToolBit Library Manager, Add toolbit…

---

- **Basic Operations:** Profile, Pocket Shape, Mill Facing, Helix, Adaptive, Slot, Drilling, Thread Milling, Engrave, Deburr, Vcarve, Flute

---

- **3D Operations:** 3D Pocket, 3D Surface, Waterline

---

- **Path Dressup:** Array, Axis Map, Boundary, Boundary2, Dogbone, Drag Knife, Lead In/Out, Mirror, Plunge Milling, Ramp Entry, Tag, Z Depth Correction

---

- **Supplemental Commands:** Comment, Stop, Custom, Probe, Path from Shape

---

- **Path Modification:** Copy Operation, Array, Simple Copy

---

- **Miscellaneous:** Area, Area Workplane

---

- **Utils:** Property Bag

---

- **ToolBit architecture:** Tools, ToolShape, ToolBit, ToolBit Library, ToolController

---

- **Additional:** Preferences, Scripting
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
