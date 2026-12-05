# Part Builder
<!-- source: https://wiki.freecad.org/Part_Builder | version: 26.3 | category: User_Documentation -->

RegularPolygon Extrude Part

| Part Builder |
| Menu location |
|---|
| Part → Shape Builder |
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
| Part Primitives |
|  |

## Description

The **Part Builder** command creates more complex shapes from various geometric primitives.

## Usage

1. There are several ways to invoke the command:

  - Press the Shape Builder button.
  - Select the **Part →  Shape Builder** option from the menu.

2. The **Create Shape** task panel opens.
3. Select the shape creation mode and optionally press the Box Selection button to use box selection instead of picking geometrical entities one by one:

  - **Edge from vertices**

    1. Select two vertices in the 3D View.

  - **Wire from edges**

    1. Select connected edges in the 3D View.
    2. Optionally check **Planar** for a planar wire.

  - **Face from vertices**

    1. Select vertices bounding the face in the 3D View.
    2. Optionally check **Planar** for a planar face.

  - **Face from edges**

    1. Select edges enclosing the face in the 3D View.
    2. Optionally check **Planar** for a planar face.

  - **Shell from faces**

    1. Select faces in the 3D View.
    2. Optionally check **Refine shape** to refine the shape.
    3. Optionally check **All faces** to include all faces in shell.

  - **Solid from shell**

    1. Select a shell in the 3D View.
    2. Optionally check **Refine shape** to refine the shape.

4. Press the Create button.
5. The object is created.
6. Optionally create additional objects.
7. Press the Close button to close the task panel and finish the command.

## Examples

### Edge from two vertices

### Wire from edges

### Face from vertices

### Face from edges

## Notes

A possible workflow to create a solid from a wireframe could be:

- Draw a wireframe-model of your shape using the tools in the Draft Workbench (for example line and wire).
- Create all faces with "face from edges".
- Create a "shell from faces".
- Create a "solid from shell".

RegularPolygon Extrude Part Part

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
