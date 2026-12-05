# Part ReverseShape
<!-- source: https://wiki.freecad.org/Part_ReverseShape | version: 26.3 | category: User_Documentation -->

MakeSolid SimpleCopy Part

| Part ReverseShape |
| Menu location |
|---|
| Part → Reverse Shapes |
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
| *None* |
|  |

## Description

The **Part ReverseShape** command creates parametric copies with reversed face normals from selected objects.

## Usage

1. Select one or more objects.
2. Select the **Part →  Reverse Shapes** option from the menu.
3. For each selected object a reversed shape is created.

## Notes

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be used as source objects.
- To see the effect of the command change the View**Lighting** property of the reversed shape to `One side` and if required change **Edit → Preferences → Display → Light Sources → Backlight**.

## Properties

See also: Property View.

A Part ReverseShape object is derived from a Part Feature object and inherits all its properties. It also has the following additional property:

### Data

Reverse

- Data**Source** (`Link`): specifies the linked source shape.

MakeSolid SimpleCopy Part Part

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
