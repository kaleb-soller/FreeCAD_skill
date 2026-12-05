# Part CrossSections
<!-- source: https://wiki.freecad.org/Part_CrossSections | version: 26.3 | category: User_Documentation -->

Section Offset Part

| Part CrossSections |
| Menu location |
|---|
| Part → Cross-Section |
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
| Part Section |
|  |

## Description

The **Part CrossSections** command creates one or more cross-sections through the selected shape, parallel to one of the default global planes (XY, XZ or YZ).

## Usage

1. Select a shape.
2. There are several ways to invoke the command:

  - Press the Cross-Section button.
  - Select the **Part →  Cross-Section** option from the menu.

3. The **Cross Sections** task panel opens.

  - Define the guiding plane.
  - Define the position (height of the cross-section).
  - Optionally, check **Sections** to create more than one cross-section:

    - Checking *On both sides* will distribute the cross-sections on each side of the guiding plane location.
    - Set the count.

4. Press OK to close the task panel.
5. A **Cross-Section** object will be created, it inherits the name of the selected shape and adds the suffix **_cs**.

## Notes

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be used as source objects.
- The resulting object is not parametric, that is it is not linked to the original shape.
- A single object is created, even with more than one cross-section.

## Example

Inputs

Result

Section Offset Part Part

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
