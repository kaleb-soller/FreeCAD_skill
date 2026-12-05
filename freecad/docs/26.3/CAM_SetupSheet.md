# CAM SetupSheet
<!-- source: https://wiki.freecad.org/CAM_SetupSheet | version: 26.3 | category: User_Documentation -->

FAQ Postprocessor Customization CAM

## Description

Using a **SetupSheet** allows the user to customize how the various property values for operations will be calculated. The user always has the option to override the SetupSheet values with an explicit value or change the way SetupSheet values are calculated.

Since SetupSheets are part of the CAM Job, values do not changes the default behavior of CAM. Rather, they change only the behaviour within the context of the current job.

SetupSheets are particularly useful when saved with a Job Template.

## Properties

- Data**VertRapid**: Sets the Vertical Rapid Rate in new Tool Controllers. (Used in post processors that support customizable Rapid rates)
- Data**HorizRapid**: Sets the Horizontal Rapid Rate in new Tool Controllers. (Used in post processors that support customizable Rapid rates)
- Data**SafeHeightOffset**: The usage of this field depends on SafeHeightExpression (see below)
- Data** SafeHeightExpression**: The result of this expression will be used to set the Safe Height of operations.
- Data**ClearanceHeightOffset**: The usage of this field depends on ClearanceHeightExpression (see below)
- Data**ClearanceHeightExpression**: The result of this expression will be used to set the Clearance Height of operations.
- Data**StartDepthExpression**: The result of this expression will be used to set the StartDepth property of operations.
- Data** FinalDepthExpression**: The result of this expression will be used to set the FinalDepth property of operations.
- Data**StepDownExpression**: The result of this expression will be used to set the StepDown property of operations.

## Operation Parameters

The following are pulled from:

- OpFinalDepth - The value of the FinalDepth property
- OpStartDepth - The value of the FinalDepth property
- OpToolDiameter - The value of the Tool Diameter property of the Tool Controller referenced by the operation.

## SetupSheet Values

Other values in the SetupSheet can be referenced directly:

- SetupSheet.ClearanceHeightOffset
- SetupSheet.SafeHeightOffset

- StartDepth
- SafeHeightOffset
- SafeHeightExpression
- ClearanceHeightOffset
- ClearanceHeightExpression
- StartDepthExpression
- FinalDepthExpression
- StepDownExpression

FAQ Postprocessor Customization CAM CAM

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
