# PartDesign PointPattern
<!-- source: https://wiki.freecad.org/PartDesign_PointPattern | version: 26.3 | category: User_Documentation -->

Path Pattern Multi-Transform PartDesign

| PartDesign PointPattern |
| Menu location |
|---|
| Part Design → Transformation Features → Point Pattern |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| PartDesign MultiTransform |
|  |

## Description

The **PartDesign PointPattern** tool duplicates selected features or the active body at points from a shape.

Existing rectangular base feature with PT-shaped additive feature → "Point Pattern" preview mode with a sketch whose vertices define the pattern positions, and three deactivated elements (red *x* symbols deactivate elements, green *+* symbols reactivate elements) → Resulting solid (PointPattern feature)

.

Existing base feature with a spherical additive feature → "Point Pattern" preview mode with the base feature vertices defining the pattern positions, and two deactivated elements → Resulting solid (PointPattern feature)

.

## Usage

1. Optionally activate the correct Body.
2. Optionally select one or more features in the Tree View or the 3D View.
3. There are several ways to invoke the tool:

  - Press the Point Pattern button.
  - Select the **Part Design → Transformation Features →  Point Pattern** option from the menu.

4. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
5. The **Point Pattern Parameters** task panel opens. See Options for more information.
6. Press the OK button to finish.

## Options

Coming soon ...

## Properties

See also: Property View.

A PartDesign **PointPattern** object is derived from a ... object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Originals** (`LinkList`): A list of selected features. Will be ignored, if the Data**Transform Mode** property is set to `Whole shape`.
- Data**TransformMode** (`Enumeration`):
: `Features` (default)
: `Whole shape`.

Part Design

- Data**Refine** (`Bool`): Default is `True`. Refine shape (clean up redundant edges) after operations.
- Data**Fuzzy Tolerance** (`FloatConstraint`): Default is `-1.0`. Fuzzy tolerance:
: If value > 0: use the value
: If value = 0: leave default value
: If value < 0: determine value

PointPattern

- Data (hidden)**OriginPointIndex** (`Integer`): Default is `0`. The origin point index, used for the identity transformation.
- Data**PointObject** (`LinkSub`): Sketch or shape object whose vertices define the pattern positions.
- Data**RelativeToFirst** (`Bool`): Default is `False`. Moves all transformations relative to the first one.

Transformation

- Data**SuppressedIndices** (`IntegerList`): Indices of pattern instances that are suppressed.

Path Pattern Multi-Transform PartDesign PartDesign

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
