# Sketcher ConstrainAngle
<!-- source: https://wiki.freecad.org/Sketcher_ConstrainAngle | version: 26.3 | category: User_Documentation -->

Diameter Dimension Lock Position Sketcher

| Sketcher ConstrainAngle |
| Menu location |
|---|
| Sketch → Constraints → Angle Dimension |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| KA |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher ConstrainPerpendicular |
|  |

## Description

The Sketcher ConstrainAngle tool fixes the angle between two edges (lines are then treated as infinite, and open curves are virtually extended as well), the angle of a line with the horizontal axis of the sketch, or the aperture angle of a circular arc.

## Usage

See also: Drawing aids.

### Continue mode

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - introduced in 1.0: If the **Dimensioning constraints** preference is set to `Single tool` (default): press the down arrow to the right of the  button and select the ** Angle Dimension** option from the dropdown.
  - If this preference has a different value (and in 0.21 and below): press the Angle Dimension button.
  - Select the **Sketch → Constraints →  Angle Dimension** option from the menu.
  - introduced in 1.0: Right-click in the 3D View and select the **Dimension →  Angle Dimension** option from the context menu.
  - Use the keyboard shortcut: K then A.

3. The cursor changes to a cross with the tool icon.
4. Do one of the following:

  - Select a single circular arc. introduced in 26.3
  - Select two lines.
  - Select a point and two edges (in that order).
  - Select an edge, a point and an edge (idem).

5. If a driving dimensional constraint is created, depending on the preferences, a dialog opens to edit its value. A negative value will reverse the angle direction.
6. An angle constraint is added. If a point and two edges have been selected, up to two point-on-object constraints can also be added. See Examples.
7. Optionally keep creating constraints.
8. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

### Run-once mode

1. Do one of the following:

  - Select a single line.
  - Select a single circular arc.
  - Select two lines.
  - Select a point and two edges (in any order).

2. Invoke the tool as described above, or with the following additional option:

  - Right-click in the **Elements** section of the Sketcher Dialog and select the ** Angle Dimension** option from the context menu.

3. Optionally edit the constraint value.
4. An angle constraint is added. If a point and two edges have been selected, up to two point-on-object constraints can also be added. See Examples.

## Examples

### Single line

The angle of the line with the positive X-axis of the sketch is fixed.

### Single circular arc

The aperture angle of the arc is fixed.

### Between two lines

The angle between the two lines is fixed. It is not required that the lines intersect.

### Between two edges at point

The angle between the two edges at a given point is fixed. The point can be any point, e.g. the center of a circle, the endpoint of an edge, or the origin, it can belong to either or both edges, and it can also be a point object. If required point-on-object constraint(s) are added to ensure the point lies on both (extended) edges. These additional constraints are called helper constraints.

## Scripting

Angle Constraint can be created from macros and from the Python console by using the following:

```
# line slope angle
Sketch.addConstraint(Sketcher.Constraint('Angle',iline,angle))

# angular span of arc
Sketch.addConstraint(Sketcher.Constraint('Angle',iarc,angle))

# angle between lines
Sketch.addConstraint(Sketcher.Constraint('Angle',iline1,pointpos1,iline2,pointpos2,angle))

# angle-via-point (no helper constraints are added automatically when from python)
Sketch.addConstraint(Sketcher.Constraint('AngleViaPoint',icurve1,icurve2,geoidpoint,pointpos,angle))

```

where:
:

- `Sketch` is a sketch object
- `iline, iline1, iline2` are integers specifying the lines by their ordinal numbers in `Sketch`.
- `pointpos1, pointpos2` should be 1 for start point and 2 for end point. The choice of endpoints allows to set internal angle (or external), and it affects how the constraint is drawn on the screen.
- `geoidpoint` and `pointpos` in `AngleViaPoint` are the indexes specifying the point of intersection.
- `angle` is the angle value in radians. The angle is counted between tangent vectors in counterclockwise direction. Tangent vectors are pointing from start to end for the lines (or vice versa if ending point is supplied in angle between lines mode), and along counterclockwise direction for circles, arcs and ellipses. Quantity is also accepted as an angle (e.g. `App.Units.Quantity('45 deg')`)

The Sketcher scripting page explains the values which can be used for `iline`, `iline1`, `iline2`, `pointpos1`, `pointpos2`, `geoidpoint` and `pointpos` and contains further examples on how to create constraints from Python scripts.

Diameter Dimension Lock Position Sketcher Sketcher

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
