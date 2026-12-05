# Sketcher CreateRectangle
<!-- source: https://wiki.freecad.org/Sketcher_CreateRectangle | version: 26.3 | category: User_Documentation -->

Ellipse From 3 Points Centered Rectangle Sketcher

| Sketcher CreateRectangle |
| Menu location |
|---|
| Sketch → Geometries → Rectangle |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GR |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher CreatePolyline |
|  |

## Description

The Sketcher CreateRectangle tool creates a rectangle. introduced in 1.0: The tool has four modes, two of which can also produce parallelograms. Rounded corners and creating an offset copy are optional features.

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters. introduced in 1.0
 Dim-OVP = Dimensional On-View-Parameters. introduced in 1.0

1. There are several ways to invoke the tool:

  - Press the Rectangle button.
  - Select the **Sketch → Geometries →  Rectangle** option from the menu.
  - Right-click in the 3D View and select the ** Rectangle** option from the context menu.
  - Use the keyboard shortcut: G then R.

2. The cursor changes to a cross with the current tool mode icon.
3. The **Rectangle Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
4. Optionally press the U key or check the **Rounded corners** checkbox to apply fillets to the rectangle. introduced in 1.0
5. Optionally press the J key or check the **Frame** checkbox to create a second offset shape. introduced in 1.0
6. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Corner, width, height**:

    1. Pick the first corner of the rectangle. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the opposite corner of the rectangle. Or with Dim-OVP: enter the width and/or height of the rectangle.

  - **Center, width, height**: introduced in 1.0

    1. Pick the center of the rectangle. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick a corner of the rectangle. Or with Dim-OVP: enter the width and/or height of the rectangle.

  - **3 corners**: introduced in 1.0

    1. Pick the first corner of the rectangle. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the endpoint of the first edge of the rectangle. Or with Dim-OVP: enter the length and/or angle of the first edge. The angle is relative to the X-axis of the sketch.
    3. Pick the third corner, opposite the first, of the rectangle. Or with Dim-OVP: enter the length and/or angle of the second edge. The angle is relative to the first edge. Only if this angle is 90° will the result be a rectangle.

  - **Center, 2 corners**: introduced in 1.0

    1. Pick the center of the rectangle. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the first corner of the rectangle. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    3. Pick the second corner of the rectangle. Or with Dim-OVP: enter the length and/or angle of the edge between the first and the second corner. The angle is relative to the other edge connected to the first corner. Only if this angle is 90° will the result be a rectangle.

7. If **Rounded corners** is selected: Pick a point to define the fillet radius. Or with Dim-OVP: enter it.
8. If **Frame** is selected: Pick a point to define the offset distance. Or with Dim-OVP: enter it. If the offset is inward and larger than the radius, the offset shape will not have fillets.
9. The geometry is created and applicable Pos-OVP and Dim-OVP based constraints are added.
10. If the tool runs in continue mode:

  1. Optionally keep creating rectangles.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

Ellipse From 3 Points Centered Rectangle Sketcher Sketcher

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
