# Part Defeaturing
<!-- source: https://wiki.freecad.org/Part_Defeaturing | version: 26.3 | category: User_Documentation -->

CheckGeometry BoxSelection Part

| Part Defeaturing |
| Menu location |
|---|
| Part → Defeaturing |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.18 |
| See also |
|---|
| PartDesign Defeaturing, Defeaturing Workbench, Macro Parametric Defeaturing |
|  |

## Description

The **Part Defeaturing** command can remove selected form features, such as holes, protrusions, gaps, chamfers, fillets etc. from a model.

The defeaturing command can be very useful in different contexts:

- To edit an imported solid where no history of operations is available.
- Fixing defects in the model, e.g. filling gaps, holes etc.
- Model simplification for numeric analysis, display on mobile devices, etc.

The removed form features are filled by the extension of the adjacent faces, thus no unexpected parts should appear in the result. Please note that the result is a new shape that is not linked to the original; thus, it is non-parametric.

## Usage

1. Select the face(s) to be removed from the model.
2. There are several ways to invoke the command:

  - Press the Defeaturing button.
  - Select the **Part →  Defeaturing** option from the menu.

3. A **Defeatured** object is created and the original object hidden.

CheckGeometry BoxSelection Part Part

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
