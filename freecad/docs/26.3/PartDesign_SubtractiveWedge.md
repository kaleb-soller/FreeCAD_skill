# PartDesign SubtractiveWedge
<!-- source: https://wiki.freecad.org/PartDesign_SubtractiveWedge | version: 26.3 | category: User_Documentation -->

Subtractive Prism Boolean Operation PartDesign

| PartDesign SubtractiveWedge |
| Menu location |
|---|
| Part Design → Subtractive Primitive → Subtractive Wedge |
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
| PartDesign AdditiveWedge |
|  |

## Description

The **PartDesign SubtractiveWedge** tool inserts a primitive wedge in the active Body. Its shape is combined with the existing solid through a subtraction or (introduced in 26.3) common boolean operation.

On the left: active body (A) shown in grey and primitive wedge (B) shown in transparent red; subtraction result on the right.

## Usage

1. There are several ways to invoke the tool:

  - Press the Subtractive Wedge button. **Note**: the Subtractive Wedge is part of an icon menu labelled *Subtractive Primitive*. After launching FreeCAD, the Subtractive Box is the one displayed in the toolbar. To get the Wedge, click on the down arrow besides the visible icon and select Subtractive Wedge in the menu.
  - Select the **Part Design → Subtractive Primitive →  Subtractive Wedge** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. introduced in 26.3: Optionally change the boolean **Operation** used to combine the wedge with the base solid:

  - **Subtraction** (default): the wedge removes its volume from the base solid.
  - **Common**: the wedge keeps only the volume shared between itself and the base solid, discarding everything else.

5. Optionally set the Attachment.
6. Press the OK button to close the task panel and finish the tool.
7. A Wedge feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Notes

- Wedges can be used to create pyramids by setting Data**X2min/max** and Data**Z2min/max** each so that min = max.

## Properties

A PartDesign SubtractiveWedge object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pocket.

Wedge

See PartDesign AdditiveWedge.

Subtractive Prism Boolean Operation PartDesign PartDesign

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
