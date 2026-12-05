# Sketcher ConstrainPerpendicular
<!-- source: https://wiki.freecad.org/Sketcher_ConstrainPerpendicular | version: 26.3 | category: User_Documentation -->

Parallel Constraint Tangent/Collinear Constraint Sketcher

| Sketcher ConstrainPerpendicular |
| Menu location |
|---|
| Sketch → Constraints → Perpendicular Constraint |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| N |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher ConstrainAngle |
|  |

## Description

The Sketcher ConstrainPerpendicular tool constrains two lines to be perpendicular, or two edges, or an edge and an axis, to be perpendicular at their intersection. Lines are treated as infinite, and open curves are virtually extended as well. The constraint can also connect two edges, forcing them to be perpendicular at the joint.

## Usage

See also: Drawing aids.

### Continue mode

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - Press the Perpendicular Constraint button.
  - Select the **Sketch → Constraints →  Perpendicular Constraint** option from the menu.
  - introduced in 1.0: Right-click in the 3D View and select the **Constrain →  Perpendicular Constraint** option from the context menu.
  - Use the keyboard shortcut: N.

3. The cursor changes to a cross with the tool icon.
4. Do one of the following:

  - Select two edges. One of the edges must be a straight line or an axis. The other can be any edge except a B-spline.
  - Select a point and two edges (in that order).
  - Select an edge, a point and another edge (idem).

5. A perpendicular constraint is added. If a point and two edges have been selected, up to two point-on-object constraints can also be added. See Examples.
6. Optionally keep creating constraints.
7. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

### Run-once mode

1. Do one of the following:

  - Select two edges (see above).
  - Select two endpoints belonging to different edges.
  - Select an edge and the endpoint of another edge (in any order).
  - Select a point and two edges (idem).
  - introduced in 26.3: Select two points and a straight line (in that order).

2. Invoke the tool as described above, or with one of the following additional options:

  - introduced in 1.0: Right-click in the 3D View and select the ** Perpendicular Constraint** option from the context menu.
  - Right-click in the **Elements** section of the Sketcher Dialog and select the ** Perpendicular Constraint** option from the context menu.

3. A perpendicular constraint is added. If a point and two edges have been selected, up to two point-on-object constraints can also be added. See Examples.

## Examples

### Between two edges

The two edges are made perpendicular at their (virtual) intersection. If one of the edges is a conic, a point object that has a point-on-object constraint with both (extended) edges is added.

### Between two endpoints

The endpoints are made coincident, and the edges are made perpendicular at that point.

### Between edge and endpoint

The endpoint of one edge is constrained to lie on the other edge, and the edges are made perpendicular at that point.

### Between two edges at point

The two edges are made perpendicular at a given point. The point can be any point, e.g. the center of a circle, the endpoint of an edge, or the origin, it can belong to one of the edges, and it can also be a point object. If required point-on-object constraint(s) are added to ensure the point lies on both (extended) edges. These additional constraints are called helper constraints.

### Between two points and a line

introduced in 26.3: The direction from the first selected point to the second is constrained to be perpendicular to the straight line. The points can be sketch points or points belonging to geometry, such as endpoints. No connecting line is created between them. For example, select the centers of two circles and then a straight edge to keep the centers aligned perpendicular to that edge.

## Scripting

Perpendicular Constraint can be created from macros and from the python console by using the following:

```
# direct perpendicularity
Sketch.addConstraint(Sketcher.Constraint('Perpendicular',icurve1,icurve2))

# point-to-point perpendicularity
Sketch.addConstraint(Sketcher.Constraint('Perpendicular',icurve1,pointpos1,icurve2,pointpos2))

# point-to-curve perpendicularity
Sketch.addConstraint(Sketcher.Constraint('Perpendicular',icurve1,pointpos1,icurve2))

# perpendicular-via-point (plain constraint, helpers are not added automatically)
Sketch.addConstraint(Sketcher.Constraint('PerpendicularViaPoint',icurve1,icurve2,geoidpoint,pointpos))

# direction between two points perpendicular to a straight line (26.3)
Sketch.addConstraint(Sketcher.Constraint('Perpendicular',igeo1,pointpos1,igeo2,pointpos2,iline))

```

where:
:

- `Sketch` is a sketch object
- `icurve1`, `icurve2` are two integers identifying the curves to be made perpendicular. The integers are indexes in the sketch (the value, returned by `Sketch.addGeometry`).
- `pointpos1`, `pointpos2` should be `1` for start point and `2` for end point. In the two-points-and-line form, `3` for center point can also be used.
- `geoidpoint` and `pointpos` in PerpendicularViaPoint are the indexes specifying the point of perpendicularity.
- `igeo1` and `igeo2` identify the geometry containing the two points, `pointpos1` and `pointpos2` identify those points, and `iline` identifies the straight line in the two-points-and-line form.

The Sketcher scripting page explains the values which can be used for `icurve1`, `icurve2`, `pointpos1`, `pointpos2` and `geoidpoint`, and contains further examples on how to create constraints from Python scripts.

Parallel Constraint Tangent/Collinear Constraint Sketcher Sketcher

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
