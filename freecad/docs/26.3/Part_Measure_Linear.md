# Part Measure Linear
<!-- source: https://wiki.freecad.org/Part_Measure_Linear | version: 26.3 | category: User_Documentation -->

Part This command is obsolete, it is not available in 1.0 and above.
Use Std Measure instead.

| Part Measure Linear |
| Menu location |
|---|
| Measure → Measure Linear |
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
| Std MeasureDistance, Draft Dimension |
|  |

## Description

This command measures the distance between two selected topological elements (vertex, edge, face) and displays measurements in the 3D view. The shortest distance between the two elements and the delta measurements (distances parallel to the global X, Y, Z axes) are shown.

The appearance of the measurements can be changed in the preferences.

## Usage

1. Select any combination of two elements: vertices, edges, faces
2. There are several ways to invoke the command:

  - Press the Measure Linear button.
  - Select the **Measure →  Measure Linear** option from the menu.

3. Alternatively the command can be launched without prior selection. A selection dialog then opens in the Task panel. A Control widget also provides buttons to reset the selection, toggle the measurement display in the 3D view, and clear all measurements.
4. Measurements are automatically discarded when closing the document.

## Notes

- You cannot use the Draft snap tools with this command.
- To add dimensions to drawings use the dimension tools from the TechDraw Workbench.
- For more comprehensive measuring tools, install the Manipulator Workbench (an external workbench).

Part Part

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
