# PartDesign AdditiveEllipsoid
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveEllipsoid | version: 26.3 | category: User_Documentation -->

Additive Cone Additive Torus PartDesign

| PartDesign AdditiveEllipsoid |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Ellipsoid |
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
| PartDesign SubtractiveEllipsoid |
|  |

## Description

The **PartDesign AdditiveEllipsoid** tool inserts a primitive ellipsoid in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Ellipsoid button. **Note**: the Additive Ellipsoid is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Ellipsoid, click on the down arrow besides the visible icon and select Additive Ellipsoid in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Ellipsoid** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. An Ellipsoid feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Properties

See also: Property View.

A PartDesign AdditiveEllipsoid object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Ellipsoid

- Data**Radius1** (`Length`): The radius value along the ellipsoid's vertical axis; by default, parallel to the Z-axis.
- Data**Radius2** (`Length`): The radius value along the ellipsoid's length; by default, parallel to the X-axis.
- Data**Radius3** (`Length`): The radius value along the ellipsoid's width; by default, parallel to the Y-axis. At the default value of zero, the ellipsoid forms an oblate spheroid. This has the same form as if Radius3 is identical to Radius2.
- Data**Angle1** (`Angle`): (Labelled *V parameter* in the Primitive Parameters) lower truncation of the ellipsoid, parallel to the circular cross section (-90 degrees in a full spheroid)
- Data**Angle2** (`Angle`): (Unlabelled in the Primitive Parameters) upper truncation of the ellipsoid, parallel to the circular cross section (90 degrees in a full spheroid).
- Data**Angle3** (`Angle`): (Labelled *U parameter* in the Primitive Parameters) angle of rotation of the elliptical cross section (360 degrees in a full spheroid).

Part Design

See PartDesign Pad.

Additive Cone Additive Torus PartDesign PartDesign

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
