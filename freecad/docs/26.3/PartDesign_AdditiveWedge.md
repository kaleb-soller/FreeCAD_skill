# PartDesign AdditiveWedge
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveWedge | version: 26.3 | category: User_Documentation -->

Additive Prism Pocket PartDesign

| PartDesign AdditiveWedge |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Wedge |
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
| PartDesign SubtractiveWedge |
|  |

## Description

The **PartDesign AdditiveWedge** tool inserts a primitive wedge in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Wedge button. **Note**: the Additive Wedge is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Wedge, click on the down arrow besides the visible icon and select Additive Wedge in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Wedge** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. A Wedge feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Notes

- Wedges can be used to create pyramids by setting Data**X2min/max** and Data**Z2min/max** each so that min = max.

## Properties

See also: Property View.

A PartDesign AdditiveWedge object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pad.

Wedge

- Data**Xmin/max** (`Distance`): Base face X-axis span.
- Data**Ymin/max** (`Distance`): Wedge height span.
- Data**Zmin/max** (`Distance`): Base face Z-axis span.
- Data**X2min/max** (`Distance`): Top face X-axis span.
- Data**Z2min/max** (`Distance`): Top face Z-axis span.

Additive Prism Pocket PartDesign PartDesign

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
