# PartDesign SubtractiveHelix
<!-- source: https://wiki.freecad.org/PartDesign_SubtractiveHelix | version: 26.3 | category: User_Documentation -->

Subtractive Pipe Subtractive Box PartDesign

| PartDesign SubtractiveHelix |
| Menu location |
|---|
| Part Design → Subtractive Features → Subtractive Helix |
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
| PartDesign AdditiveHelix |
|  |

## Description

The **PartDesign SubtractiveHelix** tool creates a solid in the active Body by sweeping a sketch, a 2D object, or a planar face along a helix path. Its shape is combined with the existing solid through a subtraction or (introduced in 26.3) common boolean operation.

The profile (B), is swept around axis (A) in order to produce the helical groove (C) in the pre-existing work piece.

## Usage

1. Select a single sketch or similar 2D object (resulting in a single face), or a single planar face from a sketch or other object, or from the Body itself.
2. There are several ways to invoke the tool:

  - Press the Subtractive Helix button.
  - Select the **Part Design → Subtractive Features →  Subtractive Helix** option from the menu.

3. The task panel opens.
4. Set the parameters, see Options below.
5. Inspect the helix in the 3D View to ensure there are no self-intersections.
6. Press the OK button to close the task panel and finish the tool.
7. A SubtractiveHelix feature appears under the active Body.

## Editing

See PartDesign AdditiveHelix.

## Options

The task panel offers the following settings:

### Axis

This option specifies the axis about which the sketch is to be swept.

- **Normal sketch axis**: selects the normal of the sketch that runs through the sketch origin as axis.
- **Vertical sketch axis**: selects the vertical sketch axis.
- **Horizontal sketch axis**: selects the horizontal sketch axis.
- **Construction line**: selects a construction line contained in the sketch used by the Helix. The drop down list will contain an entry for each construction line. The first construction line created in the sketch will be labelled *Construction line 1*.
- **Base (X/Y/Z)-axis**: selects the X-, Y- or Z-axis of the Body's Origin;
- **Select reference…**: allows selection in the 3D View of an edge on the Body, or a datum line.

### Mode

This controls what parameters will be used to define the helix. The choices are:

- **Pitch-Height-Angle**: definition via the height per turn and the overall height
- **Pitch-Turns-Angle**: definition via the height per turn and the number of turns
- **Height-Turns-Angle**: definition via the overall height and the number of turns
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

### Operation

introduced in 26.3

Sets the boolean operation used to combine the helix with the base solid.

- **Subtraction** (default): the helix removes the swept volume from the base solid, as in previous versions.
- **Common**: the helix keeps only the volume shared between the swept profile and the base solid, discarding everything else.

### Recompute on change

This option should be checked if **Show final result** or **Show preview overlay** is checked.

### Show final result

If checked the cumulative result of the previous features and the current operation is shown.

### Show preview overlay

If checked the result of the current operation is shown as an overlay.

## Notes

See PartDesign AdditiveHelix.

## Properties

See also: Property View.

A PartDesign SubtractiveHelix object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Helix

See PartDesign AdditiveHelix.

Part Design

See PartDesign Pocket.

Side1

See PartDesign AdditiveHelix.

Side2

See PartDesign AdditiveHelix.

Sketch Based

See PartDesign AdditiveHelix.

Subtractive Pipe Subtractive Box PartDesign PartDesign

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
