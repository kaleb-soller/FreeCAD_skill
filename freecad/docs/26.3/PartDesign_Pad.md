# PartDesign Pad
<!-- source: https://wiki.freecad.org/PartDesign_Pad | version: 26.3 | category: User_Documentation -->

Clone Revolution PartDesign

| PartDesign Pad |
| Menu location |
|---|
| Part Design → Additive Features → Pad |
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
| PartDesign Pocket |
|  |

## Description

The **PartDesign Pad** tool creates a solid in the active Body by extruding a sketch, a 2D object, or one or more faces along a straight path. Its shape is combined with the existing solid if there are previous features.

Sketch (A) on the left; end result after pad operation (B) on the right

## Usage

1. Select a single sketch or similar 2D object, or one or more faces from a single sketch or other object, or from the Body itself.
2. There are several ways to invoke the tool:

  - Press the Pad button.
  - Select the **Part Design → Additive Features →  Pad** option from the menu.

3. The task panel opens.
4. Set the parameters, see Options below. introduced in 1.1: If the **Show interactive draggers when editing features** preference is selected (default), length and taper angle parameters can be adjusted with interactive gizmos in the 3D View.
5. Press the OK button to close the task panel and finish the tool.
6. A Pad feature appears under the active Body.

## Editing

The Pad can be edited after its creation in two ways:

- Double-clicking it in the Tree View, or by right-clicking and selecting **Edit Pad** in the context menu; this brings up the task panel and (introduced in 1.1) the interactive gizmos (if enabled).
- Via the Property View.

## Options

The task panel offers the following settings:

### Start

introduced in 26.3

Sets where the pad begins. By default the pad starts at the sketch or face used as its profile.

- **Profile plane** (default): the pad starts directly at the profile's sketch plane or face.
- **Offset**: the pad starts at a numerical distance from the profile, entered in the **Offset** field.
- **Reference**: the pad starts at a face, datum plane, or sketch selected with the Pick Reference button.

This is useful to create multiple features from a single master sketch without needing separate offset planes for each one.

### Direction

introduced in 1.1 (as *Mode*)

Sets the direction(s) of the pad:

- **One sided**: the pad extends on one side of the sketch or face.
- **Two sided**: the pad extends on both sides of the sketch or face. Two sub-menus (*Side 1* and *Side 2*) appear to define the pad for each side.
- **Symmetric**: the pad is symmetrical with respect to the original sketch or face.

### Type

*For Side 1 and Side 2 if applicable.*

Offers five ways to specify the length of the pad:

- **Dimension**: enter a numeric value for the **Length** of the pad. With the **Direction** option **Symmetric** the pad will extend half the given length to either side of the sketch or face.
- **To last**: the pad will extend up to the last face of the support it encounters in its direction. If there is no support, an error message will appear.
- **To first**: the pad will extend up to the first face of the support it encounters in its direction. If there is no support, an error message will appear.
- **Up to face**: the pad will extend up to a face. Press the Select Face button and select a face or a datum plane from the Body.
- **Up to shape**: introduced in 1.0: the pad will extend up to the selected shape. Optionally press the Select Shape button and select a shape. Leave the **Select all faces** checkbox enabled or disable it, press the Select button and select the faces up to which the pad should be created.

### Offset to face

*For Side 1 and Side 2 if applicable.*

Offset from face at which the pad will end. This option is only available if **Type** (for the same side) is **To last**, **To first** or **Up to face**.

### Length

*For Side 1 and Side 2 if applicable.*

Defines the length of the pad. This option is only available if **Type** (for the same side) is **Dimension**.

### Taper angle

*For Side 1 and Side 2 if applicable.*

Tapers the pad in the extrusion direction by the given angle. A positive angle means the outer pad border gets wider. This option is only available if **Type** (for the same side) is **Dimension**.

### Reversed

Reverses the direction of the pad.

### Direction/edge

You can select the direction of the extrusion:

- **Sketch normal** or **Face normal:** The sketch or face is extruded in the direction of its normal. If you have selected several faces to be extruded, the normal of the first one will be used.
- **Select reference…:** The sketch or face is extruded in the direction of a straight edge or a datum line selected from the Body.
- **Custom direction:** The sketch or face is extruded in the direction of the specified vector.

### Length along sketch normal

Uncheck this option to measure along the specified direction. This option is not available if **Direction/edge** is **Sketch normal** or **Face normal**.

### Recompute on change

This option should be checked if **Show final result** or **Show preview overlay** is checked.

### Show final result

If checked the cumulative result of the previous features and the current operation is shown.

### Show preview overlay

If checked the result of the current operation is shown as an overlay.

## Notes

- Sketches containing B-splines often cannot be tapered properly. This is a limitation of the OpenCASCADE kernel that FreeCAD uses.
- For larger angles tapering will fail if the end face would have fewer edges than the start face/sketch.
- The algorithm used for **To first** and **To last** is:

  - Create a line through the center of gravity of the sketch
  - Find all faces of the support cut by this line
  - Choose the face where the intersection point is nearest/furthest from the sketch

: This means that the face that is found might not always be what you expected. If you run into this problem, use the **Up to face** type instead, and pick the face you want.
: For the very special case of extrusion to a concave surface, where the sketch is larger than this surface, extrusion will fail. This is an unresolved bug.

## Properties

See also: Property View.

A PartDesign Pad object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Compatibility

- Data (Hidden)**Use Legacy Taper Direction** (`Bool`): introduced in 26.3

Pad

- Data**Side Type** (`Enumeration`): `One side`, `Two sides` or `Symmetric`. introduced in 1.1
- Data**Use Custom Vector** (`Bool`): If checked, the pad direction is based on the Data**Direction** vector instead of the Data**Reference Axis**.
- Data**Direction** (`Vector`): Vector of the pad direction if Data**Use Custom Vector** is used.
- Data**Reference Axis** (`LinkSub`): The sketch normal, or an edge or datum line from the body.
- Data**Along Sketch Normal** (`Bool`): If checked, the pad length is measured along the sketch normal. Otherwise it is measured along the Data**Direction** or Data**Reference Axis**.

Part Design

- Data (Hidden)**Operation** (`Enumeration`): Not used. introduced in 26.3
- Data**Refine** (`Bool`): If checked, residual edges left after the operation are cleaned up. This property is initially set according to the user's settings (found in **Preferences → Part Design → General → Model Settings**).
- Data**Fuzzy Tolerance** (`FloatConstraint`): introduced in 1.1

Side1

- Data**Type** (`Enumeration`): `Length`, `UpToLast`, `UpToFirst`, `UpToFace` or `UpToShape`. Do not use `?TwoLengths`. Defines how the pad will end.
- Data**Length** (`Length`): The length of the pad.
- Data**Up To Face** (`LinkSub`): Face where the pad will end.
- Data**Up To Shape** (`LinkSubList`): Faces or shape(s) where the pad will end.
- Data**Offset** (`Length`): Offset from the face where the pad will end. This is only taken into account if the Data**Type** option `UpToLast`, `UpToFirst` or `UpToFace` is used.
- Data**Taper Angle** (`Angle`): Taper angle of the extrusion.

Side2

The properties in this group are only editable if Data**Side Type** is `Two sides`. See the **Side1** group for more information about the properties.

- Data**Type2** (`Enumeration`): introduced in 1.1
- Data**Length2** (`Length`)
- Data**Up To Face2** (`LinkSub`): introduced in 1.1
- Data**Up To Shape2** (`LinkSubList`): introduced in 1.1
- Data**Offset2** (`Length`): introduced in 1.1
- Data**Taper Angle2** (`Angle`)

Sketch Based

- Data**Profile** (`LinkSub`): Reference to the object or faces the pad is based on.
- Data**Midplane** (`Bool`): Deprecated, use Data**Side Type** instead.
- Data**Reversed** (`Bool`): Reverses the direction of the pad.
- Data**Allow Multi Face** (`Bool`): If checked, only the first face of Data**Profile** is used. Ignored for sketches and internal faces from sketches.

Start

- Data**Start Type** (`Enumeration`): `Profile plane`, `Offset` or `Reference`. Sets how the start of the pad is defined. introduced in 26.3
- Data**Start Offset** (`Length`): Distance between the profile and the start of the pad. Not used if Data**Start Type** is **Profile plane**. introduced in 26.3
- Data**Start Reference** (`LinkSub`): A face, plane, or sketch the pad starts from. Only used if Data**Start Type** is **Reference**. introduced in 26.3

Clone Revolution PartDesign PartDesign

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
