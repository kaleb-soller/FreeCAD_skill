# CAM DressupTag
<!-- source: https://wiki.freecad.org/CAM_DressupTag | version: 26.3 | category: User_Documentation -->

DressupRampEntry DressupZCorrect CAM

| CAM DressupTag |
| Menu location |
|---|
| CAM → Path Dressup → Tag |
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
| CAM DressupRampEntry, CAM DressupDogbone, CAM DressupDragKnife |
|  |

## Description

The CAM DressupTag command dresses up an existing path (usually a 2D contour cutting path) to leave tags that hold the part in place. Without them a part (which is not fixed to the base) is liable to fly off the machine uncontrollably as the final cut is made. The tags are intended to be broken off by hand (or using a chisel) and then filed flat to finish the part.

A video explanation of this feature is given at: https://www.youtube.com/watch?v=JZ4prlR6sps

## Usage

1. Select a contour or profile path objects.
2. Select the **CAM → Path Dressup →  Tag** option from the menu.

## Options

- **Angle** : Controls the angle of plunge and ascent when a tag is created.
- **Height** : Controls the height of the tag top from the bottom of the profile cut.
- **Radius** : Radius of the fillet for the tag.
- **Segmentation Factor** : Number of segments to approximate a rounded tag.
- **Width** : Overall width of the tag.

Tags are automatically generated evenly spaced along the contour, beginning with the largest edge. You have the option to delete any you don't like or change their locations so that they appear on the convex parts of the job where it will be easier to file off the excess material.

DressupRampEntry DressupZCorrect CAM CAM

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
