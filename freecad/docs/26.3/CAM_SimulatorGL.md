# CAM SimulatorGL
<!-- source: https://wiki.freecad.org/CAM_SimulatorGL | version: 26.3 | category: User_Documentation -->

ExportTemplate Simulator CAM

| CAM SimulatorGL |
| Menu location |
|---|
| CAM → CAM Simulator |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| PN |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| CAM Simulator |
|  |

## Description

The CAM SimulatorGL command is a new alternative to Legacy CAM Simulator. It's based on low-level OpenGL functions. To eliminate interference with the 3D View of FreeCAD, it works in a separate window with a separate OpenGL context. It's meant to be faster and more precise than the old simulator.

## Usage

1. There are several ways to invoke the command:

  - Press the CAM Simulator button.
  - Select the **CAM →  CAM Simulator** option from the menu.
  - Use the keyboard shortcut: P then N.

2. De-select any **Operations** that are not to be simulated
3. Tune the **Accuracy** setting.
4. Select the **Job** for simulation from the drop menu.
5. Press the  (Activate / resume simulation) button

  - A separate window with the simulator will open.
  - Use the left-side buttons: Play, Single-Step, Decrease/Increase simulation speed and the slider to control the animation.
  - Use the right-side buttons to: Reset camera, Show/hide overlay of base model, Orbit the model, Display the path and Enable/disable Ambient Occlusion.
  - Control the 3D View with the following mouse controls:

    - Zoom: use the mouse wheel or hold Ctrl and Shift and move the cursor to zoom in and out
    - Pan: hold the middle mouse button or Shift and move the cursor
    - Rotate: hold the middle mouse button, then press and hold the left mouse button and move the cursor or hold Alt and move the cursor

## Properties

- Data**Accuracy**: The accuracy of the simulation expressed as a percentage indicating the simulations deviation from the Job. For interactive simulation, reducing accuracy to 0.3 works much faster.
- Data**Job**: The Job used as the basis of the simulation.
- Data**Operation List**: The list of Operations selected for inclusion in the simulation.

ExportTemplate Simulator CAM CAM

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
