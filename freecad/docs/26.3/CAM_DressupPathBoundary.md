# CAM DressupPathBoundary
<!-- source: https://wiki.freecad.org/CAM_DressupPathBoundary | version: 26.3 | category: User_Documentation -->

DressupAxisMap DressupDogbone CAM

| CAM DressupPathBoundary |
| Menu location |
|---|
| CAM → Path Dressup → Boundary |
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
| CAM DressupTag, CAM DressupRampEntry |
|  |

## Description

The CAM DressupPathBoundary command allows restricting the extent of a path to a smaller part of the object. For example, restricting a profile path to just one face or part of the model.

## Usage

1. Select a path such as contour, profile or pocket operation.
2. Select the **CAM → Path Dressup →  Boundary** option from the menu.

## Options

- **Create Box**
- **Create Cylinder**
- **Extend Model's Boundary Box**: A very convenient way to limit a path is to select this option and use negative values.
- **Use Existing Solid**

## Limitations

- The *Create Box* option only sets the dimensions of the box, not its origin. To alter its origin it is necessary to adjust its *Placement* in the Tree View.

DressupAxisMap DressupDogbone CAM CAM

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
