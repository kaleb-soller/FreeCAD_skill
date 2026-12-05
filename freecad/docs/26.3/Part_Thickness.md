# Part Thickness
<!-- source: https://wiki.freecad.org/Part_Thickness | version: 26.3 | category: User_Documentation -->

Offset2D ProjectionOnSurface Part

| Part Thickness |
| Menu location |
|---|
| Part → Thickness |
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
| Part Offset, PartDesign Thickness |
|  |

## Description

The **Part Thickness** command works on a solid shape and transforms it into a hollow object, giving to each of its faces a defined and constant thickness. On some solids it allows you to significantly speed up the work, and avoids making extrusions and pockets.

Hollowed out half of a sphere

## Usage

1. Select one or more faces of an existing solid.
2. There are several ways to invoke the command:

  - Press the Thickness button.
  - Select the **Part →  Thickness** option from the menu.

3. A **Thickness** object is created and the **Thickness** task panel opens.

  - Set the parameters (see Options).
  - Optionally press the Faces button to reselect one or more faces.

4. Press OK to close the task panel.

## Options

- **Thickness**: Wall thickness of the resulting object, set the desired value.

  - A positive value will offset the faces outward
  - A negative value will offset the faces inward

- **Mode**

  - **Skin**: Only this mode is currently implemented in OCC.
  - **Pipe**: This mode has no effect as it's currently not implemented in OCC.
  - **Recto verso**: This mode has no effect as it's currently not implemented in OCC.

- **Join type**

  - **Arc**: Removes the outer edges and creates a fillet with a radius equal to the thickness defined.
  - **Tangent**: Results in sharp corners.
  - **Intersection**: Results in sharp corners.

- **Intersection**: When enabled, self-intersections in some models are avoided.
- **Self-intersection**: This option is currently not implemented in OCC and should be left with the default value (false).
- Faces: Select the faces to be removed, then click Done.
- **Update view**: Automatically updates the view in real time.

## Notes

- App Link objects linked to the appropriate object types can also be used as source objects.
- Complex shapes may produce bizarre, hard to predict results. Carefully inspect the resulting shape and save your work before applying the operation.
- As noted in the OCC documentation and mentioned in the Options section, some options are not implemented yet.

Offset2D ProjectionOnSurface Part Part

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
