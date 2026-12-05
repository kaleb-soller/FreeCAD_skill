# CAM Engrave
<!-- source: https://wiki.freecad.org/CAM_Engrave | version: 26.3 | category: User_Documentation -->

ThreadMilling Deburr CAM

| CAM Engrave |
| Menu location |
|---|
| CAM → Engrave |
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

The CAM Engrave command is primarily for engraving a Draft ShapeString onto a part. It can also be used with other flat 2D geometry, for example imported SVG-based shapes.

## Usage

1. There are several ways to invoke the command:

  - Press the Engrave button.
  - Select the **CAM →  Engrave** option from the menu.

2. In the **Base Geometry** section, select the geometry to engrave and press Add.

  - A Draft ShapeString can be used.
  - Other flat 2D geometry, such as imported SVG-based shapes, can also be used.
  - introduced in 26.3: The drawing geometry can be selected directly from the same document even if it is outside the Job's **Model** group. For example, imported SVG shapes do not need to be added as Job models before adding them to **Base Geometry**.
  - When possible, select the whole flat shape instead of selecting many individual edges in the 3D View.

3. In the **Depths** section, check and adjust the depth settings as required.
4. Confirm the operation.

## Options

- **Base**: The geometry to engrave.
- **Clear**: Clears the current geometry selection.

## Properties

### Data

Base

- Data**Placement**:
- Data**Label**: User name of the object (UTF-8)

Depth

- Data**Clearance Height**: The height needed to clear clamps and obstructions
- Data**Final Depth**: Final Depth of Tool- lowest value in Z
- Data**Safe Height**: The above which Rapid motions are allowed.
- Data**Start Depth**: Starting Depth of Tool- first cut depth in Z
- Data**Step Down**: Incremental Step Down of Tool

Path

- Data**Active**: Make False, to prevent operation from generating code
- Data**Base**: The base geometry for this operation
- Data**Comment**: An optional comment for this operation
- Data**Coolant Mode**: Coolant mode for this operation
- Data**Cycle Time**: Estimated cycle time for this operation
- Data**Start Vertex**: The vertex index to start the path from
- Data**Tool Controller**: The tool controller that will be used to calculate the path
- Data**User Label**: User assigned label

Hidden

- Data**Base Object**:
- Data**Base Shapes**:
- Data**Expression Engine**:
- Data**Label2**:
- Data**Path**:
- Data**Proxy**:
- Data**Visibility**:

### View

Empty

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
#Place code example here.

```

ThreadMilling Deburr CAM CAM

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
