# Sketcher ConstrainSymmetric
<!-- source: https://wiki.freecad.org/Sketcher_ConstrainSymmetric | version: 26.3 | category: User_Documentation -->

Equal Constraint Block Constraint Sketcher

| Sketcher ConstrainSymmetric |
| Menu location |
|---|
| Sketch → Constraints → Symmetric Constraint |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| S |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher ConstrainSymmetric tool constrains two points to be symmetrical around a line or axis, or around a third point.

## Usage

See also: Drawing aids.

### Continue mode

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - Press the Symmetric Constraint button.
  - Select the **Sketch → Constraints →  Symmetric Constraint** option from the menu.
  - introduced in 1.0: Right-click in the 3D View and select the **Constrain →  Symmetric Constraint** option from the context menu.
  - Use the keyboard shortcut: S.

3. The cursor changes to a cross with the tool icon.
4. Do one of the following:

  - Select two points and a symmetry point (in that order).
  - Select two points and a symmetry line (idem).
  - Select a point, a symmetry line and another point (idem).
  - Select a line and a symmetry point (idem).
  - introduced in 26.3: Select an element (line, arc, or open B-spline) and a symmetry line (idem).

5. A constraint is added.
6. Optionally keep creating constraints.
7. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

### Run-once mode

1. Do one of the following:

  - Select two points and a symmetry point (in that order).
  - Select two points and a symmetry line (in any order).
  - Select a line and a symmetry point (idem).
  - introduced in 26.3: Select an element (line, arc, or open B-spline) and a symmetry line (in that order).

2. Invoke the tool as described above, or with one of the following additional options:

  - introduced in 1.0: Right-click in the 3D View and select the ** Symmetric Constraint** option from the context menu.
  - Right-click in the **Elements** section of the Sketcher Dialog and select the ** Symmetric Constraint** option from the context menu.

3. A constraint is added.

## Notes

- The arrows of this constraint have the same color as dimensional constraints.

## Scripting

Two points and a symmetry line:

```
Sketch.addConstraint(Sketcher.Constraint('Symmetric', Line1, PointOfLine1, Line2, PointOfLine2, SymmetryLine))

```

Two points and a symmetry point:

```
Sketch.addConstraint(Sketcher.Constraint('Symmetric', Line1, PointOfLine1, Line2, PointOfLine2, LineS, PointOfLineS))

```

A line and a symmetry point (In the GUI one can select a line and a point, but it uses internally the same form as above, with the two extremities of the same line):

```
Sketch.addConstraint(Sketcher.Constraint('Symmetric', Line, 1, Line, 2, LineS, PointOfLineS))

```

The Sketcher scripting page explains the values which can be used for `Line1`, `Line2`, `LineS`, `Line`, `PointOfLine1`, `PointOfLine2` and `PointOfLineS`, and contains further examples on how to create constraints from Python scripts.

Equal Constraint Block Constraint Sketcher Sketcher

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
