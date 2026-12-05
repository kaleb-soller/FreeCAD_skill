# Part Section
<!-- source: https://wiki.freecad.org/Part_Section | version: 26.3 | category: User_Documentation -->

Sweep CrossSections Part

| Part Section |
| Menu location |
|---|
| Part → Section |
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
| Part CrossSections, Part Boolean, Part Cut, Part Fuse, Part Common |
|  |

## Description

The **Part Section** command creates wire geometry at the intersections of two objects. The result is fully parametric.

- An intersection of two solids/faces results in one or more section lines.
- An intersection of two lines, or a line and a solid/face, results in one or more points.

This command is an automated form of the Boolean Operation.

A cube sectioned with a cylinder

## Usage

1. Select two objects.
: The first object will be the Data**Base** of the Section, but the selection order has no impact on the result.
2. There are several ways to invoke the command:

  - Press the Section button.
  - Select the **Part →  Section** option from the menu.

3. A **Section** object will be created.

## Notes

- Two selected solids will usually result in one closed wire (or several if the objects intersect at several locations). If coplanar faces are involved, like in the example above, some more edges will be added.

Red: Section object consisting of two closed wires where the surfaces of both objects intersect

## Properties

See also: Property View.

A Part Section object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Base** (`Link`): Link to the first object.
- Data**Tool** (`Link`): Link to the second object.

Boolean

- Data (hidden)**History** (`ShapeHistory`): "Shape history".
- Data**Refine** (`Bool`): "Refine shape (clean up redundant edges) after this boolean operation". The default value is determined by the **Automatically refine model after sketch-based operation** preference. See PartDesign Preferences.

Section

- Data**Approximation** (`Bool`): Approximate the output edges.

## Links

To create sections with a section plane see Cross-sections.

Sweep CrossSections Part Part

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
