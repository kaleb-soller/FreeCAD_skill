# CAM DressupRampEntry
<!-- source: https://wiki.freecad.org/CAM_DressupRampEntry | version: 26.3 | category: User_Documentation -->

DressupLeadInOut DressupTag CAM

| CAM DressupRampEntry |
| Menu location |
|---|
| CAM → Path Dressup → Ramp Entry |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| CAM DressupTag, CAM DressupDogbone, CAM DressupDragKnife |
|  |

## Description

The CAM DressupRampEntry command dresses up an existing path to add a ramp entry.

## Usage

1. Select a contour or profile path objects.
2. Select the **CAM → Path Dressup →  Ramp Entry** option from the menu.

## Properties

- **Ramp Feed Rate** : Can either be the current vertical or horizontal feed rate or some other custom value
- **Angle** : Angle of the ramp against the vertical axis. A smaller value makes the ramp steeper.
- **Method** : Used to select different modes of ramping:

  - *RampMethod1*: goes down at the ramp angle and the moves horizontal to the target point
  - *RampMethod2*: goes horizontal first and then down at the ramp angle to the target point
  - *RampMethod3*: goes down in a zigzag way
  - *Helix*: goes down spiraling

- **Dressup Start Depth** : The distance above the target level where ramping starts
- **Use Start Depth** : Indicates that the ramping does not start above the stock level. If it is not set to true the first ramp can be steeper than expected.

From left to right: Ramp method 1, 2 and 3

Ramp method Helix

DressupLeadInOut DressupTag CAM CAM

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
