# Part Offset
<!-- source: https://wiki.freecad.org/Part_Offset | version: 26.3 | category: User_Documentation -->

CrossSections Offset2D Part

| Part Offset |
| Menu location |
|---|
| Part → 3D Offset |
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
| Part Thickness, Part 2D Offset |
|  |

## Description

The **Part Offset** command creates parallel copies of a selected shape at a certain distance from the base shape, giving a new object.

 →

Object with small offset and rounded (arc) corners.

## Usage

1. Select an object to offset.
2. There are several ways to invoke the command:

  - Press the 3D Offset button.
  - Select the **Part →  3D Offset** option from the menu.

3. An **Offset** object is created and the **Offset** task panel opens.

  - Adjust distance and parameters depending on the original object and the resulting objects validity.

4. Press OK to close the task panel.

## Notes

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be used as source objects.
- As noted in the OCC documentation and mentioned in the Properties section, some options are not implemented yet.

## Examples

 →

Object with small offset and rounded (arc) corners.

Same object with sharp (intersection) corners.

Same object with thick distance overfilling the front left gap and allowed intersections.

Arbitrary shape (Draft Wire) with a 3D Offset (ignores MODE parameter).

Same shape with a 3D Offset as SKIN and *filled* offset.

*Filled* offset with 2 Cylinders creating boolean cuts. Cylinder A goes through the FILL whilst Cylinder B only goes through the FILL and NOT through the source 2D shape.

## Properties

Offset

- Data**Source**: Source shape.
- Data**Value**: Distance to offset the faces of the source shape.
- Data**Mode**: Mode of creation. Only the *Skin* mode is currently implemented in OCC so the other two modes have no effect.
- Data**Join**: How the new corners are build up. *Intersection* gives sharp corners by linear extension of the edges. *Arc* and *Tangent* give rounded corners.

- Data**Intersection**: Allows offsets pointing inwards to "overflow" the gap by intersecting the resulting shape until opposite faces are reached.
- Data**Self Intersection**: Not yet implemented in OCC and thus should be left with the default value (false).
- Data**Fill Offset**: When the shape was 2 dimensional, the gap between the 2 shapes gets filled. The fill is now a solid, hence the source shape is not a solid. Thus boolean operations may lead to strange results (see example above).

CrossSections Offset2D Part Part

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
