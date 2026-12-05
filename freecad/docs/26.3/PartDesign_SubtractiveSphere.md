# PartDesign SubtractiveSphere
<!-- source: https://wiki.freecad.org/PartDesign_SubtractiveSphere | version: 26.3 | category: User_Documentation -->

Subtractive Cylinder Subtractive Cone PartDesign

| PartDesign SubtractiveSphere |
| Menu location |
|---|
| Part Design → Subtractive Primitive → Subtractive Sphere |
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
| PartDesign AdditiveSphere |
|  |

## Description

The **PartDesign SubtractiveSphere** tool inserts a primitive sphere in the active Body. Its shape is combined with the existing solid through a subtraction or (introduced in 26.3) common boolean operation.

On the left: active body (A) shown in grey and primitive sphere (B) shown in transparent red; subtraction result on the right.

introduced in 1.1: The tool also has a preview mode to visualize parameter changes, and (introduced in 26.3) it was extended with a boolean Common option and a drag handle that allows to adjust the radius interactively.

### Subtraction operation

Preview of existing cube (base feature) and subtractive sphere in **Subtraction** mode (transparent red in overlay mode) with drag handle (red arrow) → Resulting solid (Sphere feature)

### Common operation

Preview of existing cube (base feature) and subtractive sphere in **Common** mode (transparent yellow in overlay mode) with drag handle (red arrow) → Resulting solid (Sphere feature)

## Usage

1. There are several ways to invoke the tool:

  - Press the Subtractive Sphere button. **Note**: the Subtractive Sphere is part of an icon menu labelled *Subtractive Primitive*. After launching FreeCAD, the Subtractive Box is the one displayed in the toolbar. To get the Sphere, click on the down arrow besides the visible icon and select Subtractive Sphere in the menu.
  - Select the **Part Design → Subtractive Primitive →  Subtractive Sphere** option from the menu.

2. The task panel opens.
3. Set the parameters. introduced in 26.3: If the **Show interactive draggers when editing features** preference is selected (default), the radius can be adjusted with an interactive gizmo in the 3D View.
4. introduced in 26.3: Optionally change the boolean **Operation** used to combine the sphere with the base solid:

  - **Subtraction** (default): the sphere removes its volume from the base solid.
  - **Common**: the sphere keeps only the volume shared between itself and the base solid, discarding everything else.

5. Optionally set the Attachment.
6. Press the OK button to close the task panel and finish the tool.
7. A Sphere feature appears under the active Body.

## Editing

See PartDesign AdditiveBox.

## Properties

See also: Property View.

A PartDesign SubtractiveSphere object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pocket.

Sphere

See PartDesign AdditiveSphere.

Subtractive Cylinder Subtractive Cone PartDesign PartDesign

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
