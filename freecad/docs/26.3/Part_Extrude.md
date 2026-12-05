# Part Extrude
<!-- source: https://wiki.freecad.org/Part_Extrude | version: 26.3 | category: User_Documentation -->

Builder Revolve Part

| Part Extrude |
| Menu location |
|---|
| Part → Extrude |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Draft Trimex, PartDesign Pad |
|  |

## Description

The **Part Extrude** command extends a shape by a specified distance, in a specified direction. The output shape type will vary depending on the input shape type and the options selected.

In most common scenarios, the following lists the expected output shape type from a given input shape type,

- Extruding a Vertex (point) will produce a straight Edge (Line)
- Extruding an open edge (e.g. line, arc) will produce an open face (e.g. plane)
- Extruding a closed edge (e.g. circle) will optionally produce a closed face (e.g. an open-ended cylinder) or if the parameter "solid" is "true" will produce a solid (e.g. a closed solid cylinder)
- Extruding an open Wire (e.g. a Draft Wire) will produce an open shell (several joined faces)
- Extruding a closed Wire (e.g. a Draft Wire) will optionally produce a shell (several joined faces) or if the parameter "solid" is "true" will produce a solid
- Extruding a face (e.g. plane) will produce a solid (e.g. Cuboid)
- Extruding a Draft ShapeString will produce a compound of solids (the string is a compound of the letters which are each a solid)
- Extruding a shell of faces will produce a Compsolid.

Examples of extrusion

## Usage

1. Optionally select one or more shapes in the 3D View or in the Tree View.
2. There are several ways to invoke the command:

  - Press the Extrude button.
  - Select the **Part →  Extrude** option from the menu.

3. The **Extrude** task panel opens.

  - Optionally click on an item in the **Shape** list to (re-) select a shape.
  - Optionally keep Shift pressed and click on an item in the **Shape** list to either add the shape to the selection, or to remove it from the selection.
  - Set the direction and length and optionally other parameters (see Properties for more details).

4. Press OK to close the task panel.
5. One **Extrude** object will be created for each selected shape.

Each input shape is placed underneath its Extrude object.

## Task panel

- OK button creates the extrusion, and closes the panel.

- Close button closes the panel, without doing anything.

- Apply button creates the extrusion, but does not close the panel. You can then select another shape from the list at the bottom and create more extrusions.

- Direction radio buttons: sets the way the extrusion direction is computed.

- Reversed checkbox: reverses the extrusion direction.

- Select button: click it, and then pick an edge in the 3D View. That edge will appear in text field next to the button, in the format "ObjectName:EdgeN". You can also type the link manually or erase it. The values X, Y, Z will be filled according to the edge direction.

- X, Y, Z buttons: Click a button to set extrusion direction to the positive axis. Click it again to set it to the negative axis.

- X, Y, Z input fields: set or display the direction vector of extrusion. If both lengths are zero, the length of this vector sets the length of extrusion, and values are always in mm, regardless of unit preferences.

- Length fields: set the length of the extrusion. These input fields have unit support.

- Symmetric: spreads out the extrusion into both directions, so that the profile remains in the middle.

- Taper angle along: draft angle for the along direction. Positive angle means profile is expanded at other end of extrusion.

- Taper angle against: idem for the against direction.

- Create solid checkbox: if checked, extruding a closed wire or edge will yield a solid. It is checked by default, if a closed wire was preselected before invoking Part Extrude.

- Shape list: here you select which shapes to extrude. If multiple objects are selected, multiple Extrude objects are created.

## Notes

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be used as profiles and to specify the direction.

- The task panel does not offer a preview, yet. Apply will create an extrusion object every time you click it, which can be useful as preview; however, they will remain and yet another one will be created as you click OK. Undo can be useful to clean them up before clicking OK.

## Comparison with PartDesign Pad

PartDesign Pad is also an extrusion feature, but there are important differences:

- Part Extrude always creates a standalone shape. PartDesign Pad fuses the extrusion result to the rest of the Body.
- Part Extrude can be placed anywhere in the model tree. PartDesign Pad can only be placed inside a PartDesign Body.
- Part Extrude can extrude any object that has a Part geometry (OpenCASCADE shape), except for solids and CompSolids.
- Part Extrude can extrude individual faces of other objects. PartDesign Pad will only accept either Sketch or faces of PartDesign objects as a profile.

## Properties

See also: Property View.

A Part Extude object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Extrude

- Data**Base** (`Link`): The shape to extrude.
- Data**Dir** (`Vector`): The extrusion direction. If Data**Dir Mode** is `Custom` you can edit this property, otherwise it is read-only.
- Data**Dir Mode** (`Enumeration`): Sets how Data**Dir** is controlled. `Custom` means Data**Dir** is editable. `Edge` means Data**Dir** is obtained from an edge (line) linked by Data**Dir Link**. `Normal` means Data**Dir** is perpendicular to the plane of the input shape.
- Data**Dir Link** (`LinkSub`): Parametric link to an edge (line) that sets the extrusion direction.
- Data**Length Fwd** (`Distance`): Length of extrusion along direction. If both Data**Length Fwd** and Data**Length Rev** are zero, the length of the Data**Dir** vector is used.
- Data**Length Rev** (`Distance`): Length of additional extrusion, against direction.
- Data**Solid** (`Bool`): If true, extruding a closed edge or a closed wire will yield a solid. If False, a shell will result.
- Data**Reversed** (`Bool`): Reverses the extrusion direction.
- Data**Symmetric** (`Bool`): If true, extrusion is centered at the input shape, and the total length is Data**Length Fwd**. Data**Length Rev** is ignored.
- Data**Taper Angle** (`Angle`): Applies an angle to the extrusion, so that sides of the extrusion are drafted by the specified angle. Positive angle means the cross-section expands. Inner structures receive the opposite taper angle. This is done to facilitate the design of molds and molded parts.
- Data**Taper Angle Rev** (`Angle`): Sets the taper for the reversed part of the extrusion (the part from Data**Length Rev**).
- Data (Hidden)**Face Maker Class** (`String`): Superseded by Data**Face Make Mode** (read-only).
- Data**Face Make Mode** (`Enumeration`): If Data**Solid** is true, the facemaker class to use when converting wires to faces, otherwise ignored. The options are `Simple`, `Cheese`, `Extrusion` and `Bullseye` (default).

Builder Revolve Part Part

- **Primitives:** Cube, Cylinder, Sphere, Cone, Torus, Tube, Primitive, Shape Builder

---

- **Creation and modification:** New Sketch, Extrude, Revolve, Mirror, Scale, Fillet, Chamfer, Face From Wires, Ruled Surface, Loft, Sweep, Section, Cross-Sections, 3D Offset, 2D Offset, Thickness, Project on Surface, Appearance per Face

---

- **Boolean:** Compound, Explode Compound, Compound Filter, Linear Link Array, Polar Link Array, Circular Link Array, Path Link Array, Point Link Array, Boolean Operation, Cut, Union, Intersection, Connect Shapes, Embed Shapes, Cutout Shape, Boolean Fragments, Slice Apart, Slice to Compound, Boolean XOR, Check Geometry, Defeaturing

---

- **Other tools:** Box Selection, Shape From Mesh, Points From Shape, Convert to Solid, Reverse Shapes, Simple Copy, Transformed Copy, Shape Element Copy, Refine Shape, Set Tolerance, Persistent Section Cut, Attachment

---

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
