# Sketcher Translate
<!-- source: https://wiki.freecad.org/Sketcher_Translate | version: 26.3 | category: User_Documentation -->

Select Vertical Axis Rotate/Polar Transform Sketcher

| Sketcher Translate |
| Menu location |
|---|
| Sketch → Sketcher Tools → Move / Array Transform |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| W |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher Translate tool moves or optionally creates copies of selected elements. Copies are evenly distributed along one or two directions. A *Symmetric* option can distribute copies evenly on both sides of the original. introduced in 26.3

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters.
 Dim-OVP = Dimensional On-View-Parameters.

### Move geometry

1. Select one or more edges and/or point objects. introduced in 1.1: External geometry can also be selected. Constraints restricted to the selected elements are also processed. Any other constraints associated with the elements will be deleted.
2. There are several ways to invoke the tool:

  - Press the Move / Array Transform button.
  - Select the **Sketch → Sketcher Tools →  Move / Array Transform** option from the menu.
  - Right-click in the 3D View and select the ** Move / Array Transform** option from the context menu.
  - Use the keyboard shortcut: W.

3. The cursor changes to a cross with the tool icon.
4. The **Translate Parameters** section is added at the top of the Sketcher Dialog.
5. Pick the start point of the translation vector. Or with Pos-OVP: enter its X- and/or Y-coordinate.
6. Pick the end point of the translation vector. Or with Dim-OVP: enter the length and/or angle of the vector. The angle is relative to the X-axis of the sketch.
7. The elements are moved. No Pos-OVP or Dim-OVP based constraints are added.

### Copy geometry

1. Select one or more edges and/or point objects. introduced in 1.1: External edges can also be selected. Constraints restricted to the selected elements are also processed.
2. Invoke the tool as described above.
3. The cursor changes to a cross with the tool icon.
4. The **Translate Parameters** section is added at the top of the Sketcher Dialog.
5. Optionally change the number of **Copies** along the first vector:

  - Enter a number.
  - Press the U key to increase the number.
  - Press the J key to decrease the number.

6. Optionally change the number of **Rows** along the second vector:

  - Enter a number.
  - Press the R key to increase the number.
  - Press the F key to decrease the number.

7. Optionally check the **Symmetric** checkbox to distribute the copies evenly on both sides of the original along the first vector instead of only in one direction. introduced in 26.3
8. Optionally check the **Apply equal constraints** checkbox to exclude dimensional constraints from the operation, and instead apply equal constraints between the original objects and their copies.
9. Pick the start point of the first vector. Or with Pos-OVP: enter its X- and/or Y-coordinate. This vector defines the offset between copies.
10. Pick the end point of the first vector. Or with Dim-OVP: enter the length and/or angle of the vector. The angle is relative to the X-axis of the sketch.
11. If there are two or more rows: Pick the end point of the second vector. Or with Dim-OVP: enter the length and/or angle of the vector. The angle is relative to the X-axis of the sketch. This vector defines the offset between rows.
12. The elements are copied. No Pos-OVP or Dim-OVP based constraints are added.

Select Vertical Axis Rotate/Polar Transform Sketcher Sketcher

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
