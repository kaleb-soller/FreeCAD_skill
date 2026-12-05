# Sketcher Rotate
<!-- source: https://wiki.freecad.org/Sketcher_Rotate | version: 26.3 | category: User_Documentation -->

Move/Array Transform Scale Sketcher

| Sketcher Rotate |
| Menu location |
|---|
| Sketch → Sketcher Tools → Rotate / Polar Transform |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| ZP |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher Rotate tool rotates or optionally creates rotated copies of selected elements. The total number of elements (including the original) can be set directly, and full 360-degree patterns can be created by entering the angle for a full circle. A *Symmetric* option was added to distribute the elements evenly on both sides of the original. introduced in 26.3

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters.
 Dim-OVP = Dimensional On-View-Parameters.

1. Select one or more edges and/or point objects. introduced in 1.1: External geometry can also be selected. Constraints, except horizontal and vertical constraints, restricted to the selected elements are also processed. If the original elements are rotated, any other constraints associated with them will be deleted.
2. There are several ways to invoke the tool:

  - Press the Rotate / Polar Transform button.
  - Select the **Sketcher → Sketcher Tools →  Rotate / Polar Transform** option from the menu.
  - Right-click in the 3D View and select the ** Rotate / Polar Transform** option from the context menu.
  - The keyboard shortcut: Z then P.

3. The cursor changes to a cross with the tool icon.
4. The **Rotate Parameters** section is added at the top of the Sketcher Dialog.
5. Optionally set the total number of **Elements** (including the original; the default of 1 keeps only the original): introduced in 26.3

  - Enter a number.
  - Press the U key to increase the number.
  - Press the J key to decrease the number.

6. Optionally check the **Symmetric** checkbox to distribute the elements evenly on both sides of the original instead of only in the rotation direction. For an even total, the original element is replaced by two symmetric elements. introduced in 26.3
7. Optionally check the **Apply equal constraints** checkbox to exclude dimensional constraints from the operation, and instead apply equal constraints between the original objects and their copies.
8. Pick the rotation center. Or with Pos-OVP: enter its X- and/or Y-coordinate.
9. Pick a point to define the reference angle. Or with Dim-OVP: enter it.
10. Pick a point to define rotation angle. Or with Dim-OVP: enter it.
11. The original elements are rotated or rotated copies are created. No Pos-OVP or Dim-OVP based constraints are added.

## Notes

- It can be advisable to use Sketcher RemoveAxesAlignment before using this tool.
- 1.1 and below: the field specified the number of additional copies rather than the total number of elements, and entering 0 rotated the original elements in place without creating copies.

Move/Array Transform Scale Sketcher Sketcher

- **General:** New Sketch, Edit Sketch, Attach Sketch, Reorient Sketch, Validate Sketch, Merge Sketches, Mirror Sketch, Leave Sketch, Align View to Sketch, Toggle Section View, Cancel Editing, Stop Operation, Grid, Snap, Rendering Order

---

- **Geometries:** Point, Polyline, Line, Arc From Center, Arc From 3 Points, Elliptical Arc, Hyperbolic Arc, Parabolic Arc, Circle From Center, Circle From 3 Points, Ellipse From Center, Ellipse From 3 Points, Rectangle, Centered Rectangle, Rounded Rectangle, Triangle, Square, Pentagon, Hexagon, Heptagon, Octagon, Polygon, Slot, Arc Slot, B-Spline, Periodic B-Spline, B-Spline From Knots, Periodic B-Spline From Knots, Text, Toggle Construction Geometry

---

- **Constraints:**

  - **Dimensional Constraints:** Dimension, Horizontal Dimension, Vertical Dimension, Distance Dimension, Radius/Diameter Dimension, Radius Dimension, Diameter Dimension, Angle Dimension, Lock Position
  - **Geometric Constraints:** Coincident Constraint (Unified), Coincident Constraint, Point-On-Object Constraint, Horizontal/Vertical Constraint, Horizontal Constraint, Vertical Constraint, Parallel Constraint, Perpendicular Constraint, Tangent/Collinear Constraint, Equal Constraint, Symmetric Constraint, Block Constraint, Group Constraint, Refraction Constraint
  - **Constraint Tools:** Toggle Driving/Reference Constraints, Toggle Constraints

---

- **Sketcher Tools:** Fillet, Chamfer, Trim Edge, Split Edge, Extend Edge, External Projection, External Intersection, Carbon Copy, Select Origin, Select Horizontal Axis, Select Vertical Axis, Move/Array Transform, Rotate/Polar Transform, Scale, Offset, Mirror, Remove Axes Alignment, Delete All Geometry, Delete All Constraints, Copy Elements, Cut Elements, Paste Elements

---

- **B-Spline Tools:** Geometry to B-Spline, Increase B-Spline Degree, Decrease B-Spline Degree, Increase Knot Multiplicity, Decrease Knot Multiplicity, Insert Knot, Join Curves

---

- **Visual Helpers:** Select Under-Constrained Elements, Select Associated Constraints, Select Associated Geometry, Select Redundant Constraints, Select Conflicting Constraints, Toggle Circular Helper for Arcs, Toggle B-Spline Degree, Toggle B-Spline Control Polygon, Toggle B-Spline Curvature Comb, Toggle B-Spline Knot Multiplicity, Toggle B-Spline Control Point Weight, Toggle Internal Geometry, Switch Virtual Space

---

- **Additional:** Sketcher Dialog, Preferences, Sketcher scripting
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
