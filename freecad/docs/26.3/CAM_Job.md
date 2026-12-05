# CAM Job
<!-- source: https://wiki.freecad.org/CAM_Job | version: 26.3 | category: User_Documentation -->

Sanity CAM

| CAM Job |
| Menu location |
|---|
| CAM → New Job |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| PJ |
| Introduced in version |
|---|
| - |
| See also |
|---|
| CAM Post, CAM Postprocessor Customization |
|  |

## Description

The CAM Job command creates a new Job object in the active document. The Job object contains the following information:

1. A list of Tool-Controller definitions, specifying the geometry, Feeds, and Speeds for the Path Operations Tools.
2. A Workflow sequential list of Path Operations.
3. A Base Body—a clone used for offset.
4. A Stock, representing the raw material that will be milled to CAM Workbench.
5. A SetupSheet, containing inputs used by the Path Operations, including static values and formulas.
6. Configuration parameters specifying the output G-Code job's destination path, file name, and extension, and the postprocessor (used to generate the appropriate dialect for the target CNC Controller, and customize Units, Tool Changes, Parking, etc.).

## Usage

1. There are several ways to invoke the command:

  - Press the New Job button.
  - Select the **CAM →  New Job** option from the menu.
  - Use the keyboard shortcut: P then J.

The Job GUI dialog box has five horizontally aligned tabs: **General**, **Output**, **Setup**, **Tools**, and **Workplan**. The user can at any time utilize the OK or Cancel options within the dialog.

## General

- **Label**: The label of the Job as displayed in the Tree View.
- **Model**: The Base Object which defines by its shape the paths of the job. If it is a Part Design object, it is usually the Body you select here. If you have an element selected in the tree *before* you click the "Add Job" icon that element is already entered here. You can change it by selecting a different element from the dropdown menu.
- **Description**: You can add some notes to the job here. Notes are only for your information and have no effect on the path.

## Output

- **Output File**: Set the name, extension, and the file path of the G-Code output. You can use the following placeholders:

  - **%D** directory of the active document
  - **%d** name of the active document (without extension)
  - **%M** user macro directory
  - **%j** name of the job

- **Processor**: Select the postprocessor for your machine.
- **Arguments**: Add arguments for the postprocessor as needed.
- **Machine**: Optionally select a machine configuration. When a machine is selected, it defines the postprocessor and related output settings for the job.

## Setup

- **Stock**: set the size and shape of the raw material.
- **Orientation**: Selected Edge or Face is used to orient Base or Stock accordingly.
- **Alignment**: select a Vertex to set origin or move Base or Stock

## Tools

Add the tool(s) from your Tooltable that you need for the operations at this job.

After adding a tool, you can set/change the feedrate and spindle speed if you need a different feedrate in this job. A change here doesn't change the parameters stored in the tooltable.

You can delete the default tool if you have your own tool added.

## Workplan

If you have a job that contains more than one path operation, you can determine in which order the operations should be done. To reorder, select an operation and push the up or down button.

Sanity CAM CAM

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
