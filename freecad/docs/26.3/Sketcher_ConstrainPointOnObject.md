# Sketcher ConstrainPointOnObject
<!-- source: https://wiki.freecad.org/Sketcher_ConstrainPointOnObject | version: 26.3 | category: User_Documentation -->

Coincident Constraint Horizontal/Vertical Constraint Sketcher

| Sketcher ConstrainPointOnObject |
| Menu location |
|---|
| Sketch → Constraints → Point-On-Object Constraint |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| O |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher ConstrainCoincidentUnified, Sketcher ConstrainCoincident |
|  |

## Description

The Sketcher ConstrainPointOnObject tool fixes points on edges or axes. Lines are treated as infinite, and open curves are virtually extended as well.

introduced in 1.0: This tool is replaced by the Sketcher ConstrainCoincidentUnified tool if the **Unify coincident and point-on-object constraints** option is selected in the preferences.

## Usage

See also: Drawing aids.

### Continue mode

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - Press the Point-On-Object Constraint button.
  - Select the **Sketch → Constraints →  Point-On-Object Constraint** option from the menu.
  - Use the keyboard shortcut: O.

3. The cursor changes to a cross with the tool icon.
4. Select a single point and a single edge (in any order).
5. A constraint is added.
6. Optionally keep creating constraints.
7. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

### Run-once mode

1. Do one of the following:

  - Select a single point and a single edge (in any order).
  - Select several points and a single edge (idem).
  - Select a single point and several edges (idem).

2. Invoke the tool as described above, or with the following additional option:

  - Right-click in the **Elements** section of the Sketcher Dialog and select the ** Point-On-Object Constraint** option from the context menu.

3. Depending on the selection one or more constraints are added.

## Scripting

The constraint can be created from macros and from the Python console by using the following command:

`Sketch.addConstraint(Sketcher.Constraint('PointOnObject',LineMoving,PointOfLineMoving,LineFixed))`

- `Sketch` is a sketch object.
- `LineMoving` is the number that designates the line, which contains the point that has to be moved on the `LineFixed` (the line which is fixed).
- `PointOfLineMoving` is the number of the vertex of line `LineMoving`, that has to be moved on the `LineFixed`.
- `LinedFixed` is the number of the line to be affixed on the point `PointOfLineMoving`.

The Sketcher scripting page explains how to identify the numbers that designate lines and points.

Coincident Constraint Horizontal/Vertical Constraint Sketcher Sketcher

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
