# PartDesign AdditiveTorus
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveTorus | version: 26.3 | category: User_Documentation -->

Additive Ellipsoid Additive Prism PartDesign

| PartDesign AdditiveTorus |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Torus |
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
| PartDesign SubtractiveTorus |
|  |

## Description

The **PartDesign AdditiveTorus** tool inserts a primitive torus in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Torus button. **Note**: the Additive Torus is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Torus, click on the down arrow besides the visible icon and select Additive Torus in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Torus** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. A Torus feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Properties

See also: Property View.

A PartDesign AdditiveTorus object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pad.

Torus

- Data**Radius1** (`Length`): Radius of the imaginary orbit around which the circular cross-section revolves. (The distance between the center of the torus and the center of the revolving cross section)
- Data**Radius2** (`Length`): Radius of the circular cross-section defining the form of the torus.
- Data**Angle1** (`Angle`): (Labelled *V parameter* in the Primitive Parameters) lower truncation of the torus, parallel to the circular cross section (-180 degrees in a full torus). A bug in the sources causes unexpected results at changing Angle1.
- Data**Angle2** (`Angle`): (Unlabelled in the Primitive Parameters) upper truncation of the ellipsoid, parallel to the circular cross section (180 degrees in a full torus). A bug in the sources causes unexpected results at changing Angle2.
- Data**Angle3** (`Angle`): (Labelled *U parameter* in the Primitive Parameters) angle of rotation of the circular cross section (360 degrees in a full torus).

Additive Ellipsoid Additive Prism PartDesign PartDesign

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
