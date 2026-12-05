# Part ToleranceSet
<!-- source: https://wiki.freecad.org/Part_ToleranceSet | version: 26.3 | category: User_Documentation -->

RefineShape SectionCut Part

| Part ToleranceSet |
| Menu location |
|---|
| Part → Compound → Set Tolerance |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.1 |
| See also |
|---|
| *None* |
|  |

## Description

The **Part ToleranceSet** command creates a parametric copy of selected objects with all contained tolerances set to at least a certain minimum value. The created object behaves like a compound if multiple objects are selected/added to the feature, or as a single shape if only one object is selected.

Tolerances affect subsequent OCCT functions such as boolean operations. Tolerances of sub-shapes can be inspected with the help of Subshapebinders and the Check Geometry command.

## Usage

1. Select one or more objects.
2. Select the **Part → Compound →  Set Tolerance** option from the menu.
3. A Tolerance object is created and the original object hidden.

## Properties

Tolerance Set

- Data**Objects**: Objects to have tolerance adjusted.
- Data**Refine**: If true, refinement of the resulting shape is enabled.
- Data**max Tolerance**: Sets the maximum tolerance for the shape and all subshapes (if any).
- Data**min Tolerance**: Sets the minimum tolerance for the shape and all subshapes (if any).

RefineShape SectionCut Part Part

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
