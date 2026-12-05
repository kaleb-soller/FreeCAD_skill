# Sketcher ConstrainCoincidentUnified
<!-- source: https://wiki.freecad.org/Sketcher_ConstrainCoincidentUnified | version: 26.3 | category: User_Documentation -->

Lock Position Coincident Constraint Sketcher

| Sketcher ConstrainCoincidentUnified |
| Menu location |
|---|
| Sketch → Constraints → Coincident Constraint |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| C |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Sketcher ConstrainCoincident, Sketcher ConstrainPointOnObject |
|  |

## Description

The Sketcher ConstrainCoincidentUnified tool creates a coincident constraint between points, fixes points on edges or axes (lines are then treated as infinite, and open curves are virtually extended as well), or creates a concentric constraint between circles, arcs and/or ellipses (by making their centers coincident).

This tool replaces the Sketcher ConstrainCoincident and Sketcher ConstrainPointOnObject tools if the **Unify coincident and point-on-object constraints** option is selected in the preferences.

## Usage

See also: Drawing aids.

### Continue mode

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - Press the Coincident Constraint button.
  - Select the **Sketch → Constraints →  Coincident Constraint** option from the menu.
  - Right-click in the 3D View and select the **Constrain →  Coincident Constraint** option from the context menu.
  - Use the keyboard shortcut: C.

3. The cursor changes to a cross with the tool icon.
4. Do one of the following:

  - Select two points.
  - Select two edges of circles, arcs, ellipses or arcs of ellipses.
  - Select a single point and a single edge (in any order).

5. A constraint is added.
6. Optionally keep creating constraints.
7. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

### Run-once mode

1. Do one of the following:

  - Select two or more points.
  - Select two or more edges of circles, arcs, ellipses or arcs of ellipses.
  - Select a single point and a single edge (in any order).
  - Select several points and a single edge (idem).
  - Select a single point and several edges (idem).

2. Invoke the tool as described above, or with the following additional option:

  - Right-click in the 3D View and select the ** Coincident Constraint** option from the context menu.

3. Depending on the selection one or more constraints are added.

## Notes

- introduced in 1.0: Points with coincident constraints are marked with the **Constraint symbols** color.

Lock Position Coincident Constraint Sketcher Sketcher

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
