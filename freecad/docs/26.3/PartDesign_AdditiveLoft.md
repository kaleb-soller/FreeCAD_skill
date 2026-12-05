# PartDesign AdditiveLoft
<!-- source: https://wiki.freecad.org/PartDesign_AdditiveLoft | version: 26.3 | category: User_Documentation -->

Revolution Additive Pipe PartDesign

| PartDesign AdditiveLoft |
| Menu location |
|---|
| Part Design → Additive Features → Additive Loft |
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
| PartDesign AdditivePipe, PartDesign SubtractiveLoft |
|  |

## Description

The PartDesign Additive Loft tool creates a solid in the active Body by making a transition between two or more sketches (also referred to as cross-sections). If the Body already contains features, the additive loft will be merged to them.

On the left: cross-sections (A), (B) and (C); created Additive Loft on the right.

## Usage

### Dialog-based workflow

1. There are several ways to invoke the tool:

  - Press the Additive Loft button.
  - Select the **Part Design → Additive Features →  Additive Loft** option from the menu.

2. In the **Select Attachment** dialog select a sketch to be used as base profile object and click OK.

  - Alternatively, either a single sketch or the face of a 3D object can be selected prior to pressing the Additive Loft button.

3. In the **Loft Parameters**, press the Add Section button.
4. Select the next sketch in the 3D View. Repeat to select more sketches in the order you want them to be lofted through. You can change the section order any time later in the loft dialog by dragging sections in the list to the desired position.
5. Set options if needed and click OK.

### Selection-based workflow

1. Select several sketches. It is hereby important in what order you select them:

  - The sketch selected at first will become the base profile object in the next step
  - The sketches selected after the first one will become the loft sections. Also here the selection order is important: The sketch selected as second will become the first loft section, the one selected as third becomes the second section and so on. (You can change the section order any time later in the loft dialog by dragging sections in the list to the desired position.
  - The first or last selection can also be a face of a 3D object.

2. There are several ways to invoke the tool:

  - Press the Additive Loft button.
  - Select the **Part Design → Additive Features →  Additive Loft** option from the menu.

3. Set options if needed and click OK.

## Options

- **Ruled surface**: makes straight transitions between cross-sections. Does not apply to a loft with two cross-sections. If not checked, transitions will be smooth.
- **Closed**: makes a transition from the last cross-section to the first, creating a loop.

## Notes

- To better control the shape of the loft, it is recommended that all cross-sections have the same number of segments. For example, for a loft between a rectangle and a circle, the circle should be broken down into 4 connected arcs.
- You can loft from or toward a single vertex from a sketch or the body.
- Vertices can only be either the start or end of a loft. Otherwise the loft body would consist of two solids connected at a single point. This would violate the CAD kernel's definition of a 3D object.
- A cross-section cannot lie on the same plane as the one immediately preceding it.
- If the sketch has inner geometry, then the order in which the sketch geometry is created should be the same for all sections. Either start all sections with the inner geometry, or start them all with the outer. Otherwise an invalid loft will be created where inner and outer walls cross.
- It is not possible to loft disjoint or crossing loops.
- Some failure modes will turn the part black.

## Links

- Part Loft Technical Details explains how a Part Loft is created, much of its content is relevant to the PartDesign Additive Loft.

## Properties

See also: Property View.

A PartDesign AdditiveLoft object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Loft

- Data**Sections** (`LinkSubList`): lists the sections used.
- Data**Ruled** (`Bool`): see Options.
- Data**Closed** (`Bool`): see Options.

Part Design

See PartDesign Pad.

Side1

- Data**Up To Face** (`LinkSub`): non applicable.
- Data**Up To Shape** (`LinkSubList`)

Side2

- Data**Up To Face2** (`LinkSub`): introduced in 1.1
- Data**Up To Shape2** (`LinkSubList`): introduced in 1.1

Sketch Based

- Data**Profile** (`LinkSub`): the base profile object of the loft.
- Data**Midplane** (`Bool`): non applicable.
- Data**Reversed** (`Bool`): non applicable.
- Data**Allow Multi Face** (`Bool`): non applicable.

Revolution Additive Pipe PartDesign PartDesign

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
