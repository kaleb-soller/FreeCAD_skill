# CAM Drilling
<!-- source: https://wiki.freecad.org/CAM_Drilling | version: 26.3 | category: User_Documentation -->

Slot ThreadMilling CAM

| CAM Drilling |
| Menu location |
|---|
| CAM → Drilling |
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

The CAM Drilling command generates a drilling Operation in the Job.

Above: CAM Drilling operation sample

## Usage

1. There are several ways to invoke the command:

  - Press the Drilling button.
  - Select the **CAM →  Drilling** option from the menu.
  - Currently, any faces or edges selected before invoking the Drilling operation are ignored during initial hole selection.
  - It is best to ensure a suitable drill is already included in the Job Tools before starting. This improves initial hole selection.

2. In the **Operation** section:

  - Select a **ToolController**.
  - Select a **Coolant Mode**.
  - Optionally enable and adjust the following:

    - **Peck** set the **Depth**.
    - **Dwell** set the **Time** in seconds.
    - **Extended Depth**.

3. In the **Base Geometry** section confirm that the list matches the holes that are intended for processing, and adjust add, enable, or disable, as necessary. Holes can be added by selecting the wall faces of the Holes.
4. In the **Depths** section check, and if required adjust, the **Start Depth** and **Final Depth**.
5. In the **Heights** section check, and if required adjust, the **Safe Height** and the **Clearance Height**.
6. Press the OK button to generate the drilling path(s).

## Notes

- When using edges for Base Geometry, always select the bottom edge of the hole.
- Always verify the tool chosen is the correct diameter for the hole(s) selected.
- **Peck disabled** generates (G81 canned drill cycles). **Peck enabled** generates (G83 canned drill cycles).
- **Dwell enabled** is currently unsupported, but is intended to generate (G82 canned drill cycles).

## Properties

** *Note* **: Not all of these Properties are available in the Task Window Editor. Some are only accessible in the Data tab of the Property View panel for this Operation.

Base

Note: It is suggested that you do not edit the Placement property of path operations. Rather, move or rotate the CAM Job model as needed.

- Data**Placement**: Overall placement[position and rotation] of the object - with respect to the origin (or origin of parent object container)

  - Data**Angle**: Angle in degrees applied to rotation of the object around Axis property value
  - Data**Axis**: Axis (one or multiple) around which to rotate the object, set in sub-properties: X, Y, Z

    - Data**X**: X-axis value
    - Data**Y**: Y-axis value
    - Data**Z**: Z axis value

  - Data**Position**: Position of the object, set in sub-properties: X, Y, Z - with respect to the origin (or origin of parent object container)

    - Data**X**: X-distance value
    - Data**Y**: Y-distance value
    - Data**Z**: Z-distance value

- Data**Label**: User-provided name of the object (UTF-8)
- Data**Disabled**: List of disabled features

Depth

- Data**Clearance Height**: The height needed to clear clamps and obstructions
- Data**Final Depth**: Final Depth of Tool- lowest value in Z
- Data**Safe Height**: The height above which Rapid motions are allowed. (Rapid safety height between locations)
- Data**Start Depth**: Starting depth of Tool - *first cut depth in Z*

Drill

- Data**Add Tip Length**: Calculate the tip length and subtract from final depth
- Data**Dwell Enabled**: Enable dwell
- Data**Dwell Time**: The time to dwell between peck cycles
- Data**Peck Depth**: Incremental Drill depth before retracting to clear chips
- Data**Peck Enabled**: Enable pecking
- Data**Retract Height**: The height where feed starts and height during retract tool when path is finished
- Data**Return Level**: Controls how tool retracts Default=G98

Path

- Data**Active**: Make False, to prevent operation from generating code
- Data**Comment**: An optional comment for this Operation
- Data**User Label**: User assigned label
- Data**Tool Controller**: Defines the Tool controller used in the Operation

Rotation (*when available*)

- Data**Attempt Inverse Angle**: Automatically attempt Inverse Angle if initial rotation is incorrect.
- Data**B_Axis Error Override**: Visually orient B(y) rotations to model (error in FreeCAD rendering).
- Data**Enable Rotation**: Enable rotation to gain access to holes not normal to Z axis.
- Data**Inverse Angle**: Inverse the angle of the rotation. * **Example:** change a rotation from -22.5 to 22.5 degrees.*
- Data**Reverse Direction**: Reverse orientation of Operation by 180 degrees.

## Tasks Window Editor Layout

*Descriptions for the settings are provided in the Properties list above.*

This section is simply a layout map of the settings in the window editor for the Operation.

### Base Geometry

- **Add**: Adds selected element(s) which should be the base(s) for the path(s).
- **Delete**: Delete the selected item(s) in the Base Geometry list.
- **Clear**: Clear all items in the Base Geometry list.

### Base Location

- **Add**: Add an (X,Y) coordinate location to the current drilling operation.
- **Remove**: Remove the selected location item(s) from the Base Location list.
- **Edit**: Edit the selected location item.

### Depths

- **Start Depth**:
- **Final Depth**:

### Heights

- **Safe Height**:
- **Clearance Height**:

### Operation

- **Tool Controller**:
- **Retract Height**:
- **Peck**:
- **Peck Depth**:
- **Dwell**:
- **Dwell Time**:
- **Use Tip Length**:

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
#Place code example here.

```

Slot ThreadMilling CAM CAM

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
