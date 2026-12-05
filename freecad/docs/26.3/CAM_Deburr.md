# CAM Deburr
<!-- source: https://wiki.freecad.org/CAM_Deburr | version: 26.3 | category: User_Documentation -->

Engrave Vcarve CAM

| CAM Deburr |
| Menu location |
|---|
| CAM → Deburr |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.18 |
| See also |
|---|
| *None* |
|  |

## Description

The CAM Deburr command is primarily for deburring an edge.

## Usage

1. There are several ways to invoke the command:

  - Press the Deburr button.
  - Select the **CAM →  Deburr** option from the menu.

2. The **Deburr** task panel opens. See Options.
3. Select **Base Geometry**.
4. Specify the required parameters.
5. Press the OK button.

## Options

After selecting the geometry in the **Base Geometry** section of the task panel you can press Apply to see the tool path as defined by the default options.

Next you can check your depths/step down and heights, just like with other path commands.

The Final step is to activate the **Operation** section where you can specify the following:

- **Tool controller**: Select the tool to use.
- **Coolant Mode**: Select `None`, `Flood` or `Mist`.
- **Directions**: Select `CW` (clockwise) or `CCW` (counter-clockwise).
- **W**: The dimension of your edge.
- **h**: The offset from the bottom of the tool. It's a safety feature because if the tip gets above the edge it won't cut anymore.

:

## Properties

### Data

Base

- Data**Placement**:
- Data**Label**: User name of the object (UTF-8)

Deburr

- Data**Direction**: `CCW` or `CW`.
- Data**Entry Point**: Entry point of the operation, if set to 2 it will go in 2 corners from the default.
- Data**Extra depth**: Extra depth (**h** in the task panel).
- Data (Hidden)**Join**: How to join chamfer segments, `Round` or `Miter`.
- Data (Hidden)**Side**: Side of the operation, `Outside` or `Inside`.
- Data**Width**: The width of the chamfer (**W** in the task panel).

Depth

- Data**Clearance Height**: The height needed to clear clamps and obstructions (set by default to `OpStockZMax + SetupSheet.ClearanceHeightOffset`).
- Data**Safe Height**: The height above which rapid motions are allowed. (set to `OpStockZMax + SetupSheet.SafeHeightOffset`).
- Data**Start Depth**: Starting depth of of the tool, first cut depth in Z.
- Data**Step Down**: Incremental step down of the tool.

Op Values

- Data**Op Stock ZMax**: The maximum Z value of the stock.
- Data**Op Stock ZMin**: The minimum Z value of the stock.
- Data**Op Tool Diameter**: The diameter of the tool.

Path

- Data**Active**: Make `false`, to prevent operation from generating code.
- Data**Base**: The base geometry for this operation, edges or a face.
- Data**Comment**: An optional comment for this operation.
- Data**Coolant Mode**: Coolant mode for this operation.
- Data**Cycle Time**: Estimated cycle time for this operation.
- Data**Tool Controller**: The tool controller that will be used to calculate the path.
- Data**User Label**: User assigned label.

Engrave Vcarve CAM CAM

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
