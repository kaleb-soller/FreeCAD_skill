# PartDesign AdditiveSphere
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveSphere | version: 26.3 | category: User_Documentation -->

Additive Cylinder Additive Cone PartDesign

| PartDesign AdditiveSphere |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Sphere |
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
| PartDesign SubtractiveSphere |
|  |

## Description

The **PartDesign AdditiveSphere** tool inserts a primitive sphere in the active Body as the first feature, or fuses it to the existing feature(s).

introduced in 1.1: The tool also has a preview mode to visualize parameter changes, and (introduced in 26.3) a drag handle that allows to adjust the radius interactively

Preview of existing cube (base feature) and additive sphere (transparent green in overlay mode) with drag handle (red arrow) → Resulting solid (Sphere feature)

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Sphere button. **Note**: the Additive Sphere is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. To get the Sphere, click on the down arrow besides the visible icon and select Additive Sphere in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Sphere** option from the menu.

2. The task panel opens.
3. Set the parameters. introduced in 26.3: If the **Show interactive draggers when editing features** preference is selected (default), the radius can be adjusted with an interactive gizmo in the 3D View.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. A Sphere feature appears under the active Body.

## Editing

See PartDesign AdditiveBox.

## Properties

See also: Property View.

A PartDesign AdditiveSphere object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Part Design

See PartDesign Pad.

Sphere

- Data**Radius**: Radius of the sphere.
- Data**Angle1**: (Labelled *V parameter* in the Primitive Parameters) lower truncation of the sphere, parallel to the circular cross section (-90 degrees in a full sphere)
- Data**Angle2**: (Unlabelled in the Primitive Parameters) upper truncation of the sphere, parallel to the circular cross section (90 degrees in a full sphere).
- Data**Angle3**: (Labelled *U parameter* in the Primitive Parameters) angle of rotation of the cross section (360 degrees in a full sphere).

Additive Cylinder Additive Cone PartDesign PartDesign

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
