# CAM ExportTemplate
<!-- source: https://wiki.freecad.org/CAM_ExportTemplate | version: 26.3 | category: User_Documentation -->

Post SimulatorGL CAM

| CAM ExportTemplate |
| Menu location |
|---|
| CAM → Export Template |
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
| CAM SetupSheet |
|  |

## Description

The CAM ExportTemplate tool provides a convenient mechanism to save commonly used Job definitions from within an existing Job. This facilitates the setup of future Jobs, that are largely similar, by allowing Job template import during the Job creation process.

The **Edit → Preferences → CAM → Job Preferences → Defaults → Template** sets the default template.

## Usage

1. Select the **CAM →  Export Template** option from the menu.
2. Select elements for inclusion from the **Export Template** configuration dialog.
3. The template must be saved in the Macro directory or the CAM directory, as configured in the CAM Preferences.
4. The template name must follow the pattern of job_<template name>.json. When shown in the selection combobox, the job_ prefix and the extension are left out.
5. Press the OK button and save the template.

## Options

## Post Processing

- Postprocessor selection
- Postprocessor arguments
- Output file name

## Stock

- Extent: Stock Size
- Placement: Stock Location

## Setup Sheet

- Operation Heights
- Operation Depths
- Tool Rapid Speeds

## Tool controllers

- Selected Tool controllers.

Post SimulatorGL CAM CAM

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
