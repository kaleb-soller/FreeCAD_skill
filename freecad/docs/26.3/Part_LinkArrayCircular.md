# Part LinkArrayCircular
<!-- source: https://wiki.freecad.org/Part_LinkArrayCircular | version: 26.3 | category: User_Documentation -->

LinkArrayPolar LinkArrayPath Part

| Part LinkArrayCircular |
| Menu location |
|---|
| Part/Assembly → Link Arrays → Circular Link Array |
| Workbenches |
|---|
| Part, Assembly |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| *None* |
|  |

## Description

The **Part LinkArrayCircular** command creates a Link array from a selected object by placing copies along concentric circles.

The command can be used on many 3D objects such as those created with the Part Workbench, but also on assembly instances created with the Assembly Workbench.

## Usage

1. Optionally select one object.
2. There are several ways to invoke the command:

  - Press the Circular Link Array button.
  - Select the **Part/Assembly → Link Arrays →  Circular Link Array** option from the menu.

3. The **Circular Link Array** task panel opens. See Options for more information.
4. If you have not yet selected an object, press the Select Object button and select one object.
5. Enter the required parameters in the task panel.
6. Press the OK button to finish the command.

## Options

- Select the **Axis** to specify the axis about which the array will be created. It can be X-, Y- or Z-axis, or a selected reference.
- Enter the **Radial distance** to specify the radial distance between the circular layers. Must be larger than zero.
- Enter the **Tangential distance** to specify the tangential distance between the elements in the circular layers. Must be larger than zero.
- Enter the number of **Concentric circles**. The element at the center counts as one circle. Must be at least `2`.
- Enter the **Symmetry** value. This number determines how the elements are distributed. A value of `3`, for example, results in a pattern with three equal 120° pie segments. Larger values for the **Symmetry** and the **Tangential distance** result in fewer or even no elements on the inner layers.
- Press the Cancel button to abort the command.

LinkArrayPolar LinkArrayPath Part Part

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
