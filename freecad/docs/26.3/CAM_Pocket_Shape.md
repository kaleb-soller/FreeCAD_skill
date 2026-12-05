# CAM Pocket Shape
<!-- source: https://wiki.freecad.org/CAM_Pocket_Shape | version: 26.3 | category: User_Documentation -->

Profile Helix CAM

| CAM Pocket Shape |
| Menu location |
|---|
| CAM → Pocket Shape |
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

The CAM Pocket Shape command creates a pocketing operation from selected bottom faces, or walls, of one or more pockets of the jobs base object.

The CAM Pocket Shape object is made to be part of a CAM Job.

## Usage

1. Select the bottom or the wall(s) of a pocket. While it is usually easier to select the bottom, the walls have to be selected when a pocket goes through all.
2. introduced in 26.3: Horizontal edges can also be selected. Edges are combined into wires, and a closed horizontal wire is converted into a pocket face.
3. There are several ways to invoke the command:

  - Press the Pocket Shape button.
  - Select the **CAM →  Pocket Shape** option from the menu.

4. Adjust the desired properties.

## Properties

** *Note* **: Not all of these Properties are available in the Task Window Editor. Some are only accessible in the Data tab of the Properties View panel for this Operation.

Base

Note: It is suggested that you do not edit the Data**Placement** property of path operations. Rather, move or rotate the CAM Job model as needed.

- Data**Placement**: Overall placement[position and rotation] of the object - with respect to the origin (or origin of parent object container)

  - Data**Angle**: Angle in degrees applied to rotation of the object around Axis property value
  - Data**Axis**: Axis (one or multiple) around which to rotate the object, set in sub-properties: X, Y, Z

    - Data**X**: X-axis value
    - Data**Y**: Y-axis value
    - Data**Z**: Z-axis value

  - Data**Position**: Position of the object, set in sub-properties: X, Y, Z - with respect to the origin (or origin of parent object container)

    - Data**X**: X-distance value
    - Data**Y**: Y-distance value
    - Data**Z**: Z-distance value

- Data**Label**: User-provided name of the object (UTF-8)

Depth

- Data**Clearance Height**: The height needed to clear clamps and obstructions
- Data**Final Depth**: Final Depth of Tool- lowest value in Z
- Data**Finish Depth**: Maximum material removed on final pass. The height (thickness) of the last cutting level - *set for a better finish*.
- Data**Safe Height**: The height above which Rapid motions are allowed. (Rapid safety height between locations)
- Data**Start Depth**: Starting depth of Tool - *first cut depth in Z*
- Data**Step Down**: Incremental step down of Tool during operation

Visual reference for Depth properties (settings)

Extension

- Data**Extension Corners**: When enabled connected extension edges are combined to wires.
- Data**Extension Length Default**: Default length of extensions.

Face

- Data**Offset Pattern**: Clearing pattern to use. (Select in which manner the horizontal movements should be done.)

Path

- Data**Active**: Make False, to prevent operation from generating code
- Data**Comment**: An optional comment for this Operation
- Data**User Label**: User assigned label
- Data**Tool Controller**: Defines the Tool controller used in the Operation

Pocket

- Data**Cut Mode**: Specifies a CW or CCW move for the cut
- Data**Extra Offset**: Extra offset to apply to the operation. Direction is operation dependent. (Extra value to stay away from final profile *good for roughing toolpath*)
- Data**Min Travel**: Use 3D Sorting of Path (when multiple base geometries used).
- Data**Retract Threshold**: Distance below which the operation can stay down for repositioning moves. A value of `0` disables this behavior. introduced in 26.3: This replaces Data**Keep Tool Down**.
- Data**Start At**: Start pocketing at center or boundary.
- Data**Step Over**: Select the horizontal step over (**Percent** of tool diameter: 100% = tool diameter).
- Data**Use Outline**: Uses the outline of the base geometry.
- Data**Angle**: Angle of the clearing pattern relative to the X-axis. This property was formerly named Data**Zig Zag Angle**. It is hidden when Data**Offset Pattern** is set to `Offset`.
- Data**SortingMode**: Controls how multiple selected base geometries are ordered. `Automatic` uses automatic sorting. `Manual` follows the selection order.

Rotation

- Data**Attempt Inverse Angle**: Automatically attempt Inverse Angle if initial rotation is incorrect.
- Data**B_Axis Error Override**: Visually orient B(y) rotations to model (error in FreeCAD rendering).
- Data**Enable Rotation**: Enable rotation to gain access to pockets or areas not normal to Z axis.
- Data**Inverse Angle**: Inverse the angle of the rotation. * **Example:** change a rotation from -22.5 to 22.5 degrees.*
- Data**Reverse Direction**: Reverse orientation of Operation by 180 degrees.

Start Point

- Data**Start Point**: The start point of this path.
- Data**Use Start Point**: Make True, if manually specifying a Start Point, then enter Start Points in the property data Start Points field.

## Tasks Window Editor Layout

*Descriptions for the settings are provided in the Properties list above.*

This section is simply a layout map of the settings in the window editor for the Operation.

### Base Geometry

- **Add**: Adds selected element(s) which should be the base(s) for the path(s)
- **Delete**: Delete the selected item(s) in the Base Geometry list
- **Clear**: Clear all items in the Base Geometry list

### Extensions

- Data**Show All**: If selected, all potential extensions are visualized. Enabled extensions in purple, disabled extensions in yellow.
- Data**Extension Corners**
- Data**Extension Length Default**
- **Enable**
- **Disable**
- **Clear**

### Depths

- Data**Start Depth**
- Data**Final Depth**
- Data**Step Down**

### Heights

- Data**Safe Height**
- Data**Clearance Height**

### Operation

- Data**Tool Controller**
- Data**Cut Mode**
- Data**Pattern** (Offset Pattern)
- Data**Angle**
- Data**Step Over Percent** (Step Over)
- Data**Pass Extension**: The distance the facing operation will extend beyond the boundary shape (base geometry)

## Scripting

See also: FreeCAD Scripting Basics.

```
#Place code example here.

```

Profile Helix CAM CAM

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
