# PartDesign AdditivePrism
<!-- source: https://wiki.freecad.org/PartDesign_AdditivePrism | version: 26.3 | category: User_Documentation -->

Additive Torus Additive Wedge PartDesign

| PartDesign AdditivePrism |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Prism |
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
| PartDesign SubtractivePrism |
|  |

## Description

The **PartDesign AdditivePrism** tool inserts a primitive prism in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Prism button. **Note**: the Additive Prism is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Prism, click on the down arrow besides the visible icon and select Additive Prism in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Prism** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. Optionally change the **Angle in first direction** and/or the **Angle in second direction** to create a skewed prism.
5. Optionally set the Attachment.
6. Press the OK button to close the task panel and finish the tool.
7. A Prism feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Properties

See also: Property View.

A PartDesign AdditivePrism object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pad.

Prism

- Data**Polygon** (`IntegerConstraint`): Number of sides in the polygon cross-section of the prism.
- Data**Circumradius** (`Length`): Circumscribed radius of the polygon cross-section of the prism.
- Data**Height** (`Length`): Height of the prism.
- Data**First Angle** (`Angle`): Angle in first direction.
- Data**Second Angle** (`Angle`): Angle in second direction.

Additive Torus Additive Wedge PartDesign PartDesign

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
