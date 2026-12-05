# PartDesign SubtractiveTorus
<!-- source: https://wiki.freecad.org/PartDesign_SubtractiveTorus | version: 26.3 | category: User_Documentation -->

Subtractive Ellipsoid  ‎Subtractive Prism PartDesign

| PartDesign SubtractiveTorus |
| Menu location |
|---|
| Part Design → Subtractive Primitive → Subtractive Torus |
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
| PartDesign AdditiveTorus |
|  |

## Description

The **PartDesign SubtractiveTorus** tool inserts a primitive torus in the active Body. Its shape is combined with the existing solid through a subtraction or (introduced in 26.3) common boolean operation.

On the left: active body (A) shown in grey and primitive torus (B) shown in transparent red; subtraction result on the right.

## Usage

1. There are several ways to invoke the tool:

  - Press the Subtractive Torus button. **Note**: the Subtractive Torus is part of an icon menu labelled *Subtractive Primitive*. After launching FreeCAD, the Subtractive Box is the one displayed in the toolbar. To get the Torus, click on the down arrow besides the visible icon and select Subtractive Torus in the menu.
  - Select the **Part Design → Subtractive Primitive →  Subtractive Torus** option from the menu.

2. The task panel opens.
3. Set the parameters.
4. introduced in 26.3: Optionally change the boolean **Operation** used to combine the torus with the base solid:

  - **Subtraction** (default): the torus removes its volume from the base solid.
  - **Common**: the torus keeps only the volume shared between itself and the base solid, discarding everything else.

5. Optionally set the Attachment.
6. Press the OK button to close the task panel and finish the tool.
7. A Torus feature appears under the active Body.

## Editing

See PartDesign AdditiveCone.

## Properties

See also: Property View.

A PartDesign SubtractiveTorus object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pocket.

Torus

See PartDesign AdditiveTorus.

Subtractive Ellipsoid  ‎Subtractive Prism PartDesign PartDesign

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
