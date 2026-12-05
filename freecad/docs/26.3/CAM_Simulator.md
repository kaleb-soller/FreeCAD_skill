# CAM Simulator
<!-- source: https://wiki.freecad.org/CAM_Simulator | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. SimulatorGL Inspect CAM

| CAM Simulator |
| Menu location |
|---|
| CAM → Legacy CAM Simulator |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| PM |
| Introduced in version |
|---|
| - |
| See also |
|---|
| CAM Inspect, CAM SimulatorGL |
|  |

## Description

The CAM Simulator command allows Simulation of the CAM Job by sweeping 3D Models of the Tools used in each Operation, along the G-Code paths, subtracting material from the Stock, where the stock and tool overlap, providing visualization of the Job. This allows detection and isolation of errors prior to running the Job on a mill.

## Usage

1. There are several ways to invoke the command:

  - Press the Legacy CAM Simulator button.
  - Select the **CAM →  Legacy CAM Simulator** option from the menu.
  - Use the keyboard shortcut: P then M.

2. De-select any **Operations** that are not to be simulated
3. Tune the **Speed** and **Accuracy** settings.
4. Select the **Job** for simulation from the drop menu.
5. Use the **Path Simulator** toolbar to invoke different actions:

  - Press the  (Play) button to play or playback an animation of the operations.
  - Press the  (Fast Forward) button to increase the speed substantially (in order to quickly review complicated paths).
  - Press the  (Pause) button to pause animation for troubleshooting purposes
  - Press the  (Single-Step) button for slowing down the animation, this functionality helps troubleshooting and resolving specific cuts and/or movements.
  - Press the  (Stop) button to stop the animation.

6. Press the Cancel button will remove the stock created for the simulation. If you press OK this object will be kept in your Job.

## Properties

- Data**Playback Speed**: The speed of the simulation playback, in G-code lines/second.
- Data**Accuracy**: The accuracy of the simulation expressed as a percentage indicating the simulations deviation from the Job. For interactive simulation, reducing accuracy to 0.3 works much faster.
- Data**Job**: The Job used as the basis of the simulation.
- Data**Operation List**: The list of Operations selected for inclusion in the simulation.

SimulatorGL Inspect CAM CAM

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
