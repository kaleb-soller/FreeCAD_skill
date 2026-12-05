# PartDesign AdditiveCone
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveCone | version: 26.3 | category: User_Documentation -->

Additive Sphere Additive Ellipsoid PartDesign

| PartDesign AdditiveCone |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Cone |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| PartDesign SubtractiveCone |
|  |

## Description

The **PartDesign AdditiveCone** tool inserts a primitive cone in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Cone button. **Note**: the Additive Cone is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Cone, click on the down arrow besides the visible icon and select Additive Cone in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Cone** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. A Cone feature appears under the active Body.

## Editing

The Cone can be edited after its creation in two ways:

- Double-clicking it in the Tree View, or by right-clicking and selecting **Edit Primitive** in the context menu; this brings up the Primitive Parameters.
- Via the Property View.

## Notes

- For a complete cone, set one of its radii to zero.

## Properties

See also: Property View.

A PartDesign AdditiveCone object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Cone

- Data**Radius1** (`Length`): The radius value at the cone's base.
- Data**Radius2** (`Length`): The radius value at the cone's top. A non-zero value creates a truncated cone.
- Data**Height** (`Length`): The height of the cone along its axis.
- Data**Angle** (`Angle`): Angle of rotation of the cross section (360 degrees in a full cone).

Part Design

See PartDesign Pad.

Additive Sphere Additive Ellipsoid PartDesign PartDesign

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
