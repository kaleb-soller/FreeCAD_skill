# Part Boolean
<!-- source: https://wiki.freecad.org/Part_Boolean | version: 26.3 | category: User_Documentation -->

LinkArrayPoint Cut Part

| Part Boolean |
| Menu location |
|---|
| Part → Boolean → Boolean Operation |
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
| Part Cut, Part Fuse, Part Common, Part Section |
|  |

## Description

The **Part Boolean** command can perform four boolean operations. A task panel is used to specify the operation and the objects.

For quicker access to the boolean operations, use Part Cut, Part Fuse, Part Common and Part Section.

The Boolean Operation task panel

## Usage

1. Optionally select one or two shapes.
2. There are several ways to invoke the command:

  - Press the Boolean Operation button.
  - Select the **Part → Boolean →  Boolean Operation** option from the menu.

3. The **Boolean Operation** task panel opens.
4. Selected shapes are already checked in the shape lists.
5. Select the appropriate **Boolean Operation**. Union, Difference, and intersection only accept solid shapes, Section also accepts non-solid shapes.
6. Optionally (un)check an item in the **First shape** list.
7. Optionally (un)check an item in the **Second shape** list.
8. Optionally press the Swap Selection button to swap the shapes. This only makes sense for the Difference operation, as its result depends on the order.
9. Do one of the following:

  - Press the Apply button to confirm:

    1. A **Fuse**, **Cut**, **Common**, or **Section** object is created according to the selected operation.
    2. Optionally keep creating boolean objects.

  - Press the Close button to close the task panel and finish the command.

## Coplanar problems

The boolean operations are performed by the internal geometry kernel, OpenCASCADE Technology (OCCT). This library sometimes has problems producing boolean results when the input objects share an edge or a face. To be sure the boolean operation is successful the recommendation is that the shapes intersect each other clearly; this means that in most cases, one shape should protrude or be larger in size than the other shape.

In cases of coplanarity, even if the first boolean operation succeeds, subsequent boolean operations may fail. In this case, the problem may not be in the last operation done, but in the older ones, that is, in the nested operations as indicated in the Tree View. To troubleshoot these issues, it is recommended to use the Part CheckGeometry command to inspect all objects for problems.

Left: shapes that share a face, a boolean cut may produce incorrect results. Right: shapes that intersect each other clearly, the boolean cut will be successful in most cases.

Left: shapes that share a face, a boolean union may produce incorrect results. Right: shapes that intersect each other clearly, the boolean union will be successful in most cases.

LinkArrayPoint Cut Part Part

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
