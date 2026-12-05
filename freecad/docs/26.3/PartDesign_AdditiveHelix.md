# PartDesign AdditiveHelix
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveHelix | version: 26.3 | category: User_Documentation -->

Additive Pipe Additive Box PartDesign

| PartDesign AdditiveHelix |
| Menu location |
|---|
| Part Design → Additive Features → Additive Helix |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| PartDesign SubtractiveHelix |
|  |

## Description

The **PartDesign AdditiveHelix** tool creates a solid in the active Body by sweeping a sketch, a 2D object, or a planar face along a helix path. Its shape is combined with the existing solid if there are previous features.

The profile (B), is swept around axis (A) in order to produce the solid helix (C).

## Usage

1. Select a single sketch or similar 2D object (resulting in a single face), or a single planar face from a sketch or other object, or from the Body itself.
2. There are several ways to invoke the tool:

  - Press the Additive Helix button.
  - Select the **Part Design → Additive Features →  Additive Helix** option from the menu.

3. The task panel opens.
4. Set the parameters, see Options below.
5. Inspect the helix in the 3D View to ensure there are no self-intersections.
6. Press the OK button to close the task panel and finish the tool.
7. An AdditiveHelix feature appears under the active Body.

## Editing

The AdditiveHelix can be edited after its creation in two ways:

- Double-clicking it in the Tree View, or by right-clicking and selecting **Edit Helix** in the context menu; this brings up the task panel.
- Via the Property View.

## Options

The task panel offers the following settings:

### Axis

This option specifies the axis about which the sketch is to be swept.

- **Normal sketch axis**: selects the normal of the sketch that runs through the sketch origin as axis.
- **Vertical sketch axis**: selects the vertical sketch axis. This is the default for new helices.
- **Horizontal sketch axis**: selects the horizontal sketch axis.
- **Construction line**: selects a construction line contained in the sketch used by the Helix. The drop down list will contain an entry for each construction line. The first construction line created in the sketch will be labelled *Construction line 1*.
- **Base (X/Y/Z)-axis**: selects the X-, Y- or Z-axis of the Body's Origin.
- **Select reference…**: allows selection in the 3D View of an edge on the Body, or a datum line.

### Mode

This controls what parameters will be used to define the helix. The choices are:

- **Pitch-Height-Angle**: definition via the height per turn and the overall height.
- **Pitch-Turns-Angle**: definition via the height per turn and the number of turns.
- **Height-Turns-Angle**: definition via the overall height and the number of turns.
- **Height-Turns-Growth**: definition via the overall height, the number of turns and the growth of the helical radius. So a Height of zero leads to a path in form of a spiral. A Height and Growth of zero to leads to a path in form of a circle.

### Pitch

The distance between turns in the helix.

### Height

The height of the helix (center-center).

### Turns

The number of turns in the helix. Define as Height/Pitch

### Cone angle

Angle of the cone that forms a hull around the helix. Allowable range: [-89°, +89°].

### Left handed

If checked, the turning direction of helix is reversed from default clockwise to counterclockwise.

### Reversed

If checked, the axis direction of helix is reversed from default.

### Recompute on change

This option should be checked if **Show final result** or **Show preview overlay** is checked.

### Show final result

If checked the cumulative result of the previous features and the current operation is shown.

### Show preview overlay

If checked the result of the current operation is shown as an overlay.

## Notes

Helixes are very difficult for the underlying engine to calculate correctly because the curves involved push floating point precision to its limit. Some tips for achieving robust results:

- To avoid the risk of self-intersection, the thread profile must be slightly narrower than the pitch.
- Exact matches where the surface of the helix is perfectly aligned with the surface of another object are fragile. A thread around a bolt cylinder is an example of this. Make sure the profile extends well into the bolt. 1µm has been observed to be sufficient.
- Objects created by rotation have a seam-line. The profile must be slightly offset from the seam line. You may chose one of the default planes. Or rotate the profile sketch before adding the helix. Or use the default plane, but the other half (opposite of the seam-line).
- Performing further operations on a helix like attempting boolean operations with another object can be very sensitive to small changes. When they fail, they often break the model in surprising ways. Try to make operations on a helix either clearly overlap (interfere) or clearly not overlap. It may even work initially, and then break later when objects are moved slightly.

## Properties

See also: Property View.

A PartDesign AdditiveHelix object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Helix

- Data (ReadOnly)**Base** (`Vector`): The axis base point derived from the Data**Reference Axis**.
- Data (ReadOnly)**Axis** (`Vector`): The axis vector derived from the Data**Reference Axis**.
- Data**Reference Axis** (`LinkSub`): Reference to the axis of the helix.
- Data**Mode** (`Enumeration`): `pitch-height-angle`, `pitch-turns-angle`, `height-turns-angle` or `height-turns-growth`. The helix input mode.
- Data**Pitch** (`Length`): The axial distance between two turns.
- Data**Height** (`Length`): The total length of the helix (not accounting for the extent of the profile).
- Data**Turns** (`FloatConstraint`): The number of turns (does not need to be a whole number).
- Data**Angle** (`Angle`): The rate at which the radius of the helix increases along the axis. Allowable range: [-89°, +89°].
- Data (ReadOnly)**Growth** (`Distance`): The growth of the radius of the helix per turn.
- Data**Left Handed** (`Bool`): See Left Handed.
- Data**Reversed** (`Bool`): Reverses the direction of the helix.
- Data (Hidden)**Has Been Edited** (`Bool`): If false, the tool will propose an initial value for pitch based on the profile bounding box, so that self-intersection is avoided.
- Data**Tolerance** (`FloatConstraint`):
- Data (Hidden)**Outside** (`Bool`): Deprecated, replaced by Data**Operation**.

Part Design

See PartDesign Pad.

Side1

- Data**Up To Face** (`LinkSub`): Not used.
- Data**Up To Shape** (`LinkSubList`) Not used.

Side2

- Data**Up To Face2** (`LinkSub`): Not used. introduced in 1.1
- Data**Up To Shape2** (`LinkSubList`): Not used. introduced in 1.1

Sketch Based

- Data**Profile** (`LinkSub`): Reference to the object or face the helix is based on.
- Data**Midplane** (`Bool`): Not used.
- Data**Allow Multi Face** (`Bool`): Not used.

Additive Pipe Additive Box PartDesign PartDesign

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
