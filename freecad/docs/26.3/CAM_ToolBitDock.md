# CAM ToolBitDock
<!-- source: https://wiki.freecad.org/CAM_ToolBitDock | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ToolBitLibraryOpen Profile CAM

| CAM ToolBitDock |
| Menu location |
|---|
| CAM → Add Toolbit… |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| PT |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| CAM ToolBitLibraryOpen, CAM Tools, CAM ToolBit |
|  |

## Description

The CAM ToolBitDock command opens the Toolbit Selector.

The purpose of the selector is to display the currently selected library and allow the user to quickly add tool controllers to the CAM Job(s).

Double-clicking on a toolbit will create a single tool controller for the toolbit. Multi-selecting toolbits and pressing the 'Add to Job' button will create tool controllers for all toolbits in the library.

The user may also select multiple tools and use the 'add...' button at the bottom to add tool controllers for the selection.

|  | The top of the panel shows the name of the current library **(1)**. All tool libraries from that location are scanned and shown in the selector. The selector will remember the last selection between uses. A manager button at the top right **(4)** allows the user to launch the library manager. The library manager can be used to maintain the toolbits and to select a different library. |

## Usage

### Create Tool Controllers

1. There are several ways to open the Toolbit Selector:

  - Press the Add Toolbit… button.
  - Select the **CAM →  Add Toolbit…** option from the menu.
  - Use the keyboard shortcut: P then T.

2. Use the selector to add tool controllers to a CAM Job.

  - Doubleclick on a toolbit node **(2)** to create a toolcontroller for that toolbit.
  - select one or more toolbits and press the 'add to Job...' **(3)** button.

## Options
ToolBitLibraryOpen Profile CAM CAM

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
