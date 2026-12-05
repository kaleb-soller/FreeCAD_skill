# Part RefineShape
<!-- source: https://wiki.freecad.org/Part_RefineShape | version: 26.3 | category: User_Documentation -->

ElementCopy ToleranceSet Part

| Part RefineShape |
| Menu location |
|---|
| Part → Copy → Refine Shape |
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

The **Part RefineShape** command creates parametric copies with a refined shape from selected objects. It removes unnecessary edges from planar and cylindrical faces.

Original with 11 faces (left), and refined copy with 7 faces (right).

## Usage

1. Select one or more objects.
2. Select the **Part → Copy →  Refine Shape** option from the menu.
3. For each object a cleaned, parametric copy is created
4. The original objects are hidden.

## Notes

- Many Part objects and PartDesign features have a Data**Refine** property. Setting that property to `true` is preferable over using this command as it avoids an extra object.
- By default this command creates parametric copies. There is a fine-tuning parameter to change this to non-parametric copies.
- This command can be used after converting a mesh to a shape.
- Refining an object may prevent 3D printers from printing unwanted edges once the object is exported to a mesh format.
- Some interesting information about what is happening with placement and how to access by Python can be found in this forum post.

## Properties

See also: Property View.

A Part RefineShape object is derived from a Part Feature object and inherits all its properties. It also has the following additional property:

### Data

Refine

- Data**Source** (`Link`): specifies the linked source shape.

## Scripting

The Python command for refining a shape is the following:

```
shape.removeSplitter()

```

ElementCopy ToleranceSet Part Part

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
