# PartDesign PathPattern
<!-- source: https://wiki.freecad.org/PartDesign_PathPattern | version: 26.3 | category: User_Documentation -->

Circular Pattern Point Pattern PartDesign

| PartDesign PathPattern |
| Menu location |
|---|
| Part Design → Transformation Features → Path Pattern |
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

The **PartDesign PathPattern** tool duplicates selected features or the active body along a path. This tool allows to disable individual pattern elements.

Existing rectangular base feature with PA-shaped subtractive feature → "Path Pattern" preview mode with deactivated third and sixth element (red *x* symbols deactivate elements, green *+* symbols reactivate elements) → Resulting solid (PathPattern feature) - The extra dot is to show the location of the element origin on the path

Same sequence as above with "Align to path" option checked

## Usage

1. Optionally activate the correct Body.
2. Optionally select one or more features in the Tree View or the 3D View.
3. There are several ways to invoke the tool:

  - Press the Path Pattern button.
  - Select the **Part Design → Transformation Features →  Path Pattern** option from the menu.

4. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
5. The **Path Pattern Parameters** task panel opens. See Options for more information.
6. Press the OK button to finish.

## Options

Coming soon ...

## Properties

See also: Property View.

A PartDesign **PathPattern** object is derived from a ... object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Originals** (`LinkList`): A list of selected features. Will be ignored, if the Data**Transform Mode** property is set to `Whole shape`.
- Data**Transform Mode** (`Enumeration`):
: `Features` (default)
: `Whole shape`.

Part Design

- Data**Refine** (`Bool`): Default is `True`. Refine shape (clean up redundant edges) after operations.
- Data**Fuzzy Tolerance** (`FloatConstraint`): Default is `-1.0`. Fuzzy tolerance:
: If value > 0: use the value
: If value = 0: leave default value
: If value < 0: determine value

PathPattern

- Data**Path** (`LinkSub`): Path edges used by the pattern.
- Data**Count** (`IntegerConstraint`): Maximum number of occurrences.
- Data**Spacing Mode** (`Enumeration`): Selects how to control occurrences, options are:
: `Fixed count` (default)
: `Fixed spacing`
: `Fixed count and spacing`
- Data (hidden)**Spacing** (`Length`): Distance between occurrences.
- Data**Start Offset** (`Length`): Default is `0.0 mm`. Unused distance at path start.
- Data**End Offset** (`Length`): Default is `0.0 mm`. Unused distance at path end.
- Data**Reverse Path** (`Bool`): Default is `False`. Traverses the path in reverse.
- Data**Align** (`Bool`): Default is `True`. Aligns the occurrence X axes to the path.
- Data**Vertical Vector** (`Vector`): Default is `Vector (0.0, 0.0, 1.0)`. Preferred local Z direction when aligning occurrences.

Transformation

- Data**Suppressed Indices** (`IntegerList`): Indices of pattern instances that are suppressed.

## Notes

- If a sketch is used, the path should start at the sketch origin, and the origins of sketch and feature to be duplicated should be coincident for clarity reasons, or else the instances of the pattern need to use offset parameters.

Circular Pattern Point Pattern PartDesign PartDesign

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
