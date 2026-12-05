# Sketcher CreateRegularPolygon
<!-- source: https://wiki.freecad.org/Sketcher_CreateRegularPolygon | version: 26.3 | category: User_Documentation -->

Octagon Slot Sketcher

| Sketcher CreateRegularPolygon |
| Menu location |
|---|
| Sketch → Geometries → Polygon |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GPR |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher CreateRegularPolygon tool creates a regular polygon.

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters. introduced in 1.0
 Dim-OVP = Dimensional On-View-Parameters. introduced in 1.0

1. There are several ways to invoke the tool:

  - Press the Polygon button.
  - Select the **Sketch → Geometries →  Polygon** option from the menu.
  - Use the keyboard shortcut: G then P, then R.

2. Enter the **Number of sides** in the dialog that opens.
3. The cursor changes to a cross with the tool icon.
4. The **Polygon Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
5. Optionally change the number of **Sides** (this can also be done after picking the center):

  - Enter a number greater than two.
  - Press the U key to increase the number.
  - Press the J key to decrease the number.

6. Pick the center of the polygon. Or with Pos-OVP: enter its X- and/or Y-coordinate.
7. Pick the first point of the polygon, this also defines the radius of the circumscribed circle. Or with Dim-OVP: enter the radius of the circle and/or the angle of the first point. The angle is relative to the X-axis of the sketch. 1.1 and below: No constraint is created for this angle.
8. The polygon is created, including a circumscribed construction geometry circle, and applicable Pos-OVP and Dim-OVP based constraints are added.
9. If the tool runs in continue mode:

  1. Optionally keep creating polygons.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Notes

- The construction geometry circle is not visible outside the sketch. It cannot be deleted without breaking the geometry of the polygon.

Octagon Slot Sketcher Sketcher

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
