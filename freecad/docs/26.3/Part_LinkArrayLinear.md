# Part LinkArrayLinear
<!-- source: https://wiki.freecad.org/Part_LinkArrayLinear | version: 26.3 | category: User_Documentation -->

CompoundFilter LinkArrayPolar Part

| Part LinkArrayLinear |
| Menu location |
|---|
| Part/Assembly → Link Arrays → Linear Link Array |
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

The **Part LinkArrayLinear** command creates a Link array from a selected object by placing copies in a linear pattern along one or two selected directions.

The command can be used on many 3D objects such as those created with the Part Workbench, but also on assembly instances created with the Assembly Workbench.

## Usage

1. Optionally select one object.
2. There are several ways to invoke the command:

  - Press the Linear Link Array button.
  - Select the **Part/Assembly → Link Arrays →  Linear Link Array** option from the menu.

3. The **Linear Link Array** task panel opens. See Options for more information.
4. If you have not yet selected an object, press the Select Object button and select one object.
5. Enter the required parameters in the task panel.
6. Press the OK button to finish the command.

## Options

- Select the direction from the dropdown list to specify the first axis along which the array will be created. It can be the X-, Y- or Z-axis, or a selected reference. Press the Reverse the direction of the pattern button to invert the pattern along this axis.
- Select the **Mode**: *Extent* or *Spacing*. See the PartDesign LinearPattern page for more details.
- Specify the **Length** or **Spacing** and enter the number of **Occurrences**.
- Optionally, check the **Direction 2** box to define a second direction in the same way.
- Press the Cancel button to abort the command.

CompoundFilter LinkArrayPolar Part Part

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
