# PartDesign AdditiveBox
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveBox | version: 26.3 | category: User_Documentation -->

Additive Helix Additive Cylinder PartDesign

| PartDesign AdditiveBox |
| Menu location |
|---|
| Part Design → Additive Primitive → Additive Box |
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
| PartDesign SubtractiveBox |
|  |

## Description

The **PartDesign AdditiveBox** tool inserts a primitive box in the active Body as the first feature, or fuses it to the existing feature(s).

## Usage

1. There are several ways to invoke the tool:

  - Press the Additive Box button. **Note**: the Additive Box is part of an icon menu labelled *Additive Primitive*. After launching FreeCAD, the Additive Box is the one displayed in the toolbar. If a different primitive is displayed, click on the down arrow besides the icon and select Additive Box in the menu.
  - Select the **Part Design → Additive Primitive →  Additive Box** option from the menu.

2. The task panel opens.
3. Set the parameters. introduced in 26.3: If the **Show interactive draggers when editing features** preference is selected (default), some parameters can be adjusted with interactive gizmos in the 3D View.
4. Optionally set the Attachment.
5. Press the OK button to close the task panel and finish the tool.
6. A Box feature appears under the active Body.

## Editing

The Box can be edited after its creation in two ways:

- Double-clicking it in the Tree View, or by right-clicking and selecting **Edit Primitive** in the context menu; this brings up the task panel and (introduced in 26.3) the interactive gizmos (if enabled).
- Via the Property View.

## Properties

See also: Property View.

A PartDesign AdditiveBox object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

See Part Part2DObject.

Box

- Data**Length** (`Length`): The Box's dimension in the X-direction.
- Data**Width** (`Length`): The Box's dimension in the Y-direction.
- Data**Height** (`Length`): The Box's dimension in the Z-direction.

Part Design

See PartDesign Pad.

Additive Helix Additive Cylinder PartDesign PartDesign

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
