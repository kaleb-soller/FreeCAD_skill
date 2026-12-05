# CAM Profile
<!-- source: https://wiki.freecad.org/CAM_Profile | version: 26.3 | category: User_Documentation -->

ToolBitDock Pocket Shape CAM

| CAM Profile |
| Menu location |
|---|
| CAM → Profile |
| Workbenches |
|---|
| CAM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| *None* |
|  |

## Description

The CAM Profile command creates a contour operation based on selected features of the model. It offers three operations that were handled by separate tools in previous versions.

All operations create objects that are made to be part of a CAM Job.

These are the available operations:

### Contour operation

A Contour operation is the default. It creates a simple external contour cut of complex 3D Part-based objects. The entire Job Model serves as the input for the Operation, regardless of whether any Body Geometry is selected when the Contour command is invoked.

### Profile Face operation

A Profile Face operation creates a simple contour path from one or more selected faces of an object.

### Profile Edges operation

A Profile Edges operation creates a simple contour path from selected edges.

## Usage

1. There are several ways to invoke the command:

  - Press the Profile button.
  - Select the **CAM →  Profile** option from the menu.

2. Activate the Base Geometry section by clicking its tab, and select features from the Job model.

  - If no features are selected, the command defaults to a **Contour** operation, contouring the entire model.
  - If faces are selected, then the result is a **Profile Face** operation.
  - If edges are selected, then the result is a **Profile Edges** operation.
**NOTE**: This operation has received improvements to allow functionality on some open-edge (non-loop) selections. See the Usage Notes section below for additional information on best practice for profiling open-edges.

3. Activate the Operation section by clicking on its tab, and adjust the operation's settings as desired.
4. Optionally press the Apply button to preview the operation with the current settings.
5. Click the OK button or the Cancel button to create or cancel the operation.

**Important Note: CAM Profile doesn't take care of other details of the object. You have to adjust the properties, especially the final depth, carefully, a mistake might destroy your work piece!**

A Start point can be enabled from the Operation tab in the Tasks Window editor, using a location defined in the **Property View → Data → Start Point**.

Make additional adjustments to the operation by modifying the operation's properties in the Data tab of the Property View. Advanced properties will be located here, if any.

## Usage Notes

- The Profile operation is capable of profiling **open-edges** (one or more continuous edges that do not form a loop as seen from the *Top View*)

  - It is best to select the top edges (highest edges) for the selection. After doing so, you will need to manually set the Final Depth for the operation. Selection of bottom edges only is unpredictable and will likely return undesirable paths in many situations; however, it will return correct paths in some situations.
  - Selected edges must form a continual edge *as viewed from the Top View*. Selected top edges may have differing heights, so long as they connect at a common (X, Y) coordinate - differing Z-heights are acceptable in *some******* cases.
******In certain cases, the user will need to include in their selection the straight vertical connecting edge between two adjacent edges of different heights that share a common (X, Y) coordinate.
  - Because top edges are selected, the Final Depth for the operation will need to be set manually.
  - When profiling open-edges, the *Side* or *Cut Side* property is disabled internally even though it will likely be visible within the Task editor window and the Properties list within the Data tab.

- When profiling the entire model (a complete contour of the model) the *Side* or *Cut Side* property is set to *Outside* by default. User can adjust it depending on the configuration of the part.

## Properties

** *Note* **: Not all of these Properties are available in the Task Window Editor. Some are only accessible in the Data tab of the Properties View panel for this Operation.

Base

Note: It is suggested that you do not edit the Placement property of path operations. Rather, move or rotate the CAM Job model as needed.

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
- Data**Final Depth**: Final Depth of Tool- lowest value in Z. User must define it.
- Data**Finish Depth**: Maximum material removed on final pass. The height (thickness) of the last cutting level - *set for a better finish*.
- Data**Safe Height**: The height above which Rapid motions are allowed. (Rapid safety height between locations)
- Data**Start Depth**: Starting depth of Tool - *first cut depth in Z*. User must define it.
- Data**Step Down**: Incremental step down of Tool during operation

Visual reference for Depth properties (settings)

Path

- Data**Active**: Make False, to prevent operation from generating code
- Data**Base**: The base geometry for this operation
- Data**Comment**: An optional comment for this Operation
- Data**Coolant Mode**: The coolant mode for this operation.
- Data**Cycle Time**: The cycle time estimation for this operation.
- Data**Tool Controller**: Defines the Tool controller used in the Operation
- Data**User Label**: User assigned label

Profile

- Data**Direction**: The direction that the tool path should go around the part: Clockwise[CW] or Counterclockwise[CCW]
- Data**Expand Profile**: Extend the profile clearing beyond the Extra Offset.
- Data**Expand Profile Step Over**: Set the stepover percentage, based on the tool's diameter.
- Data**Handle Multiple Features**: Choose how to process multiple Base Geometry features. `Individually` processes each feature separately. `Collectively` combines compatible features before generating the profile path. introduced in 26.3: `Collectively` also supports Profile Edges selections and whole-model perimeter profiles.
- Data**OffsetExtra**: Extra value to stay away from final profile- good for roughing toolpath
- Data**Process Circles**: Check if you want this Profile Operation to also be applied to cylindrical holes, *which normally get drilled*.
- Data**Process Holes**: Check if this Profile Operation should also process holes in the base geometry. **Note** that this does not include cylindrical holes.
- Data**Process Perimeter**: Check if this Profile Operation should also process the outside perimeter of the base geometry shapes
- Data**Retract Threshold**: Distance below which the operation can stay down for repositioning moves. A value of `0` disables this behavior.
- Data**Side**: (Cut Side) Side of edge that tool should cut. This only matters if *Use Compensation* is True (checked).
- Data**Use Compensation**: If checked, the Profile Operation is offset by the tool radius. The offset direction is determined by the Cut Side.
- Data**SortingMode**: Controls how multiple selected features are ordered. `Automatic` uses the default path sorting. `Manual` follows the order in which the features were selected.

Rotation

- Data**Attempt Inverse Angle**: Automatically attempt Inverse Angle if initial rotation is incorrect.
- Data**Enable Rotation**: Enable rotation to gain access to pockets or areas not normal to Z axis.
- Data**Inverse Angle**: Inverse the angle of the rotation. * **Example:** change a rotation from -22.5 to 22.5 degrees.*
- Data**Limit Depth To Face**: Enforce the Z-depth of the selected face as the lowest value for final depth. Higher user values for final depth will be observed.
- Data**Reverse Direction**: Reverse orientation of Operation by 180 degrees.

Start Point

- Data**Start Point**: The custom start point for the path of this operation.

  - Data**X**: x distance value
  - Data**Y**: y distance value
  - Data**Z**: z distance value

- Data**Use Start Point**: Make True, if manually specifying a Start Point. Set the start point in the property data Start Point field.

## Tasks Window Editor Layout

*Descriptions for the settings are provided in the Properties list above.*

This section is simply a layout map of the settings in the window editor for the Operation.

### Base Geometry

- **Add**: Adds selected element(s) which should be the base(s) for the path(s)
- **Delete**: Delete the selected item(s) in the Base Geometry list
- **Clear**: Clear all items in the Base Geometry list

### Depths

- Data**Start Depth**
- Data**Final Depth**
- Data**Step Down**

### Heights

- Data**Safe Height**
- Data**Clearance Height**

### Operation

- Data**Tool Controller**
- Data**Coolant Mode**
- Data**Cut Side ****
- Data**Direction**
- Data**Extra Offset**
- Data**Enable Rotation**
- Data**Use Start Point**
- Data**Use Compensation**
- Data**Process Holes ****
- Data**Process Circles ****
- Data**Process Perimeter ****

****** Availability changes based on selections in Base Geometry section.

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
#Place code example here.

```

ToolBitDock Pocket Shape CAM CAM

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
