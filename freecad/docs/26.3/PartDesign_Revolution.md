# PartDesign Revolution
<!-- source: https://wiki.freecad.org/PartDesign_Revolution | version: 26.3 | category: User_Documentation -->

Pad Additive Loft PartDesign

| PartDesign Revolution |
| Menu location |
|---|
| Part Design → Additive Features → Revolve |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| PartDesign Groove |
|  |

## Description

The **PartDesign Revolution** tool creates a solid in the active Body by revolving a sketch, a 2D object, or one or more faces about a given axis. Its shape is combined with the existing solid if there are previous features.

Above: sketch (A) is revolved 270 degrees counter-clockwise around axis (B); resulting solid (C) is shown right.

## Usage

1. Select a single sketch or similar 2D object, or one or more faces from a single sketch or other object, or from the Body itself.
2. There are several ways to invoke the tool:

  - Press the Revolve button.
  - Select the **Part Design → Additive Features →  Revolve** option from the menu.

3. The task panel opens.
4. Set the parameters, see Options below. introduced in 1.1: If the **Show interactive draggers when editing features** preference is selected (default), angle parameters can be adjusted with interactive gizmos in the 3D View.
5. Press the OK button to close the task panel and finish the tool.
6. A Revolution feature appears under the active Body.

## Editing

The Revolution can be edited after its creation in two ways:

- Double-clicking it in the Tree View, or by right-clicking and selecting **Edit Revolution** in the context menu; this brings up the task panel and (introduced in 1.1) the interactive gizmos (if enabled).
- Via the Property View.

## Options

The task panel offers the following settings:

### Start

introduced in 26.3

Sets the angular starting position of the revolution around the axis. By default the revolution starts at the sketch or face used as its profile.

- **Profile plane** (default): the revolution starts directly at the profile's sketch plane or face.
- **Offset**: the revolution starts at an angular offset from the profile, entered in the **Offset** field.
- **Reference**: the revolution starts at a face, datum plane, or sketch selected with the Pick Reference button.

### Direction

introduced in 26.3

Sets the direction(s) of the revolution:

- **One sided**: the revolution extends on one side of the sketch or face.
- **Two sided**: the revolution extends on both sides of the sketch or face. Two sub-menus (*Side 1* and *Side 2*) appear to define the revolution for each side.
- **Symmetric**: the revolution is symmetrical with respect to the original sketch or face.

### Axis

Specifies the axis of the revolution:

- **Vertical sketch axis**: selects the vertical sketch axis.
- **Horizontal sketch axis**: selects the horizontal sketch axis.
- **Construction line**: selects a construction line from the sketch used by the revolution. The dropdown list will contain an entry for each construction line. The first construction line will be labelled *Construction line 1*.
- **Base (X/Y/Z)-axis**: selects the X-, Y- or Z-axis of the Body's origin.
- **Select reference…**: allows the selection of a straight edge or a datum line from the Body.

Note that when changing the axis, the **Reversed** option may be (un)checked automatically.

### Type

introduced in 1.0

*For Side 1 and Side 2 if applicable.*

Offers four ways to specify the angle of the revolution:

- **Angle**: enter a numeric value for the **Angle** of the revolution. With the **Direction** option **Symmetric** the revolution will extend half the given angle to either side of the sketch or face.
- **To last**: the revolution will extend up to the last face of the support it encounters in its direction. If there is no support, an error message will appear.
- **To first**: the revolution will extend up to the first face of the support it encounters in its direction. If there is no support, an error message will appear.
- **Up to face**: the revolution will extend up to a face. Press the Face button and select a face or a datum plane from the Body.

### Angle

*For Side 1 and Side 2 if applicable.*

Defines the angle of the revolution. This option is only available if **Type** (for the same side) is **Angle**. Angles larger than 360° are not possible.

### Project selected axis to profile plane

introduced in 26.3

Projects the selected axis onto the profile plane if the profile is planar (only available for planar profiles). When unchecked (default), the axis is used in its original position and direction.

### Reversed

Reverses the direction of the revolution.

### Recompute on change

This option should be checked if **Show final result** or **Show preview overlay** is checked.

### Show final result

If checked the cumulative result of the previous features and the current operation is shown.

### Show preview overlay

If checked the result of the current operation is shown as an overlay.

## Properties

See also: Property View.

A PartDesign Revolution object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Compatibility

- Data (Hidden)**Fuse Order** (`Enumeration`): introduced in 1.1

Part Design

See PartDesign Pad.

Revolution

- Data**Side Type** (`Enumeration`): `One side`, `Two sides` or `Symmetric`. introduced in 26.3
- Data (ReadOnly)**Base** (`Vector`): The axis base point derived from the Data**Reference Axis**.
- Data (ReadOnly)**Axis** (`Vector`): The axis vector derived from the Data**Reference Axis**.
- Data**Project Axis** (`Bool`): If checked, the Data**Reference Axis** is projected onto the profile plane. introduced in 26.3
- Data**Reference Axis** (`LinkSub`): Reference to the axis of the revolution.

Side1

- Data**Type** (`Enumeration`): `Angle`, `UpToLast`, `UpToFirst` or `UpToFace`. Do not use `?TwoAngles`. Defines how the revolution will end.
- Data**Angle** (`Angle`): The angle of the revolution.
- Data**Up To Face** (`LinkSub`): Face where the revolution will end.
- Data**Up To Shape** (`LinkSubList`): Not used.

Side2

The properties in this group are only editable if Data**Side Type** is `Two sides`. See the **Side1** group for more information about the properties.

- Data**Type2** (`Enumeration`): introduced in 26.3
- Data**Angle2** (`Angle`)
- Data**Up To Face2** (`LinkSub`): introduced in 1.1
- Data**Up To Shape2** (`LinkSubList`): introduced in 1.1

Sketch Based

See PartDesign Pad.

Start

See PartDesign Pad.

Pad Additive Loft PartDesign PartDesign

- **Helper tools:** New Body, New Sketch, Attach Sketch, Edit Sketch, Validate Sketch, Check Geometry, Sub-Shape Binder, Clone

---

- **Modeling tools:**

  - **Additive tools:** Pad, Revolution, Additive Loft, Additive Pipe, Additive Helix, Additive Box, Additive Cylinder, Additive Sphere, Additive Cone, Additive Ellipsoid, Additive Torus, Additive Prism, Additive Wedge
  - **Subtractive tools:** Pocket, Hole, Groove, Subtractive Loft, Subtractive Pipe, Subtractive Helix, Subtractive Box, Subtractive Cylinder, Subtractive Sphere, Subtractive Cone, Subtractive Ellipsoid, Subtractive Torus, Subtractive Prism, ‎Subtractive Wedge
  - **Boolean:** Boolean Operation

---

- **Dress-up tools:** Fillet, Chamfer, Draft, Thickness, Defeaturing
- **Transformation tools:** Mirror, Linear Pattern, Polar Pattern, Circular Pattern, Path Pattern, Point Pattern, Multi-Transform, Scale

---

- **Additional tools:** Shape Binder, Involute Gear, Sprocket, Shaft Design Wizard
- **Context menu:** Set Tip, Move Object To…, Move Feature After…, Toggle Suppressed
- **Preferences:** Preferences, Fine tuning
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
