# CAM Array
<!-- source: https://wiki.freecad.org/CAM_Array | version: 26.3 | category: User_Documentation -->

Copy SimpleCopy CAM

| CAM Array |
| Menu location |
|---|
| CAM → Path Modification → Array |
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
| *None* |
|  |

## Description

The CAM Array command creates a new path by duplicating another path several times at a certain interval distance.

## Usage

1. Select the operation you want to repeat
2. Press the Array button
3. Press Apply
4. Adjust the desired properties at the data box

## Properties

- Data**Type**: The array type: `Linear1D`, `Linear2D` or `Polar`
- Data**Offset**: The spacing between the array copies for each direction
- Data**Copies**: The number of copies (not counting the original) for each direction

introduced in 26.3: The previous percentage-based jitter control has been replaced by Data**UseJitter**. Jitter can be applied to polar arrays, and random rotation jitter is available for all array types.

- Data**UseJitter**: Enables random offsets and rotations for generated array copies
- Data**JitterMagnitude**: The maximum random translation in each direction
- Data**JitterAngle**: The maximum random rotation angle
- Data**JitterSeed**: The seed value for repeatable jitter

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
#Place code example here.

```

Copy SimpleCopy CAM CAM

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
