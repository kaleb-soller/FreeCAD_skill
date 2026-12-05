# CAM DressupLeadInOut
<!-- source: https://wiki.freecad.org/CAM_DressupLeadInOut | version: 26.3 | category: User_Documentation -->

DressupDragKnife DressupRampEntry CAM

| CAM DressupLeadInOut |
| Menu location |
|---|
| CAM → Path Dressup → Lead In/Out |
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
| CAM DressupDogbone, CAM DressupTag, CAM DressupRampEntry, CAM DressupDragKnife |
|  |

## Description

The CAM DressupLeadInOut command dresses up an existing path by adding lead-in and lead-out moves at the beginning and end of the toolpath.

## Usage

1. Select an existing path object.
2. There are several ways to invoke the command:

  - Press the Lead In/Out button.
  - Select the **CAM → Path Dressup →  Lead In/Out** option from the menu.

3. Adjust the lead-in and lead-out settings in the task panel.
4. Confirm the dressup.

## Options

- **Lead in**: Controls the entry move added before the main cutting path.
- **Lead out**: Controls the exit move added after the main cutting path.
- **Feed rate**: introduced in 26.3 The corresponding lead-in and lead-out moves use the feed rates defined for these moves in the tool controller. By default these follow the horizontal feed rate.

## Limitations

- This dressup modifies the start and end of an existing path.
- The exact result depends on the selected path and the chosen lead-in and lead-out settings.
- introduced in 26.3 CAM DressupRampEntry can also be applied to a path that already has a Lead In/Out dressup.

## Scripting

```
Add python code here

```

DressupDragKnife DressupRampEntry CAM CAM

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
