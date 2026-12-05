# Part Fillet
<!-- source: https://wiki.freecad.org/Part_Fillet | version: 26.3 | category: User_Documentation -->

Scale Chamfer Part

| Part Fillet |
| Menu location |
|---|
| Part → Fillet |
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
| Part Chamfer |
|  |

## Description

The **Part Fillet** command creates fillets (rounds) on the selected edges of a shape. A dialog allows choosing which shape and which edges to work on.

Plate with filleted corners

## Usage

1. Optionally select one or more edges in the 3D View.
2. There are several ways to invoke the command:

  - Press the Fillet button.
  - Select the **Part →  Fillet** option from the menu.

3. The **Fillet Edges** task panel opens.

  - Optionally (re-) select an item in the **Selected shape** list in the **Shape** section or in the 3D View.
  - Edit the fillet parameters.

4. Press OK to close the task panel and apply the fillet.

## Part Fillet VS. PartDesign Fillet

There is another fillet command in the PartDesign workbench. Please note that their operation is quite different. Check out the PartDesign Fillet reference page for more details on their differences.

## Notes on application of Part Fillet

Part Fillet might do nothing if the result would touch or cross the next adjacent edge. Consequently, if you do not obtain the expected result, try with a smaller **Radius** value. This is the same for Part Chamfer.

The fillet command sometimes fails when trying to fillet complex shapes. A common cause of this may be that the shape being filleted is not geometrically correct. This may be the result of lines/planes etc not being removed after previous operations used to construct the shape ( e.g. Cut/Intersection/Fusion). A number of steps can be used to minimize problems:

- Where possible leave filleting a part until the part is completely generated. This will minimize interaction of fillets with subsequent Boolean operations;
- Use the **Part → Check Geometry** to check for any errors in the shape geometry and correct;
- Use **Part → Copy → Refine Shape** to remove any artifacts introduced by previous Boolean operations before filleting (and in some cases between filleting operations in sequence);
- Consider using **Edit → Preferences → Part/Part Design** to enable automatic checking and refining of the model after Boolean and sketch based operations (performance may be affected if these options are left switched on).

Scale Chamfer Part Part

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
