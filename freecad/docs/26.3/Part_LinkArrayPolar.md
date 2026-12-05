# Part LinkArrayPolar
<!-- source: https://wiki.freecad.org/Part_LinkArrayPolar | version: 26.3 | category: User_Documentation -->

LinkArrayLinear LinkArrayCircular Part

| Part LinkArrayPolar |
| Menu location |
|---|
| Part/Assembly → Link Arrays → Polar Link Array |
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

The **Part LinkArrayPolar** command creates a Link array from a selected object by placing copies in a polar pattern about a selected axis.

The command can be used on many 3D objects such as those created with the Part Workbench, but also on assembly instances created with the Assembly Workbench.

## Usage

1. Optionally select one object.
2. There are several ways to invoke the command:

  - Press the Polar Link Array button.
  - Select the **Part/Assembly → Link Arrays →  Polar Link Array** option from the menu.

3. The **Polar Link Array** task panel opens. See Options for more information.
4. If you have not yet selected an object, press the Select Object button and select one object.
5. Enter the required parameters in the task panel.
6. Press the OK button to finish the command.

## Options

- Select the axis about which the array will be created. It can be the X-, Y- or Z-axis, or a selected reference. Press the Reverse the direction of the pattern button to invert the pattern's direction about this axis.
- Select the **Mode**: *Total Angle* or *Angular Spacing*. See the Part Design Polar Pattern page for more details.
- Specify the **Total Angle** or **Angular Spacing** and enter the number of **Occurrences**.
- Press the Cancel button to abort the command.

LinkArrayLinear LinkArrayCircular Part Part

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
