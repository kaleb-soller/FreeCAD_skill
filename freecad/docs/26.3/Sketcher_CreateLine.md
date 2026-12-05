# Sketcher CreateLine
<!-- source: https://wiki.freecad.org/Sketcher_CreateLine | version: 26.3 | category: User_Documentation -->

Polyline Arc From Center Sketcher

| Sketcher CreateLine |
| Menu location |
|---|
| Sketch → Geometries → Line |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GL |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher CreatePolyline |
|  |

## Description

The Sketcher CreateLine tool creates a line. introduced in 1.0: If On-View-Parameters are enabled the tool has three modes.

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters. introduced in 1.0
 Dim-OVP = Dimensional On-View-Parameters. introduced in 1.0

1. There are several ways to invoke the tool:

  - Press the Line button.
  - Select the **Sketch → Geometries →  Line** option from the menu.
  - Use the keyboard shortcut: G then L.

2. The cursor changes to a cross with the current tool mode icon.
3. If On-View-Parameters are enabled the **Line Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
4. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Point, length, angle**: introduced in 1.0

    1. Pick the start point of the line. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the endpoint of the line. Or with Dim-OVP: enter the length and/or angle of the line. The angle is relative to the X-axis of the sketch.

  - **Point, width, height**: introduced in 1.0

    1. Pick the start point of the line. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the endpoint of the line. Or with Dim-OVP: enter its X- and/or Y-distance from the start point.

  - **2 points**:

    1. Pick the start point of the line. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the endpoint of the line. Or with Pos-OVP: enter its X- and/or Y-coordinate.

5. The line is created and applicable Pos-OVP and Dim-OVP based constraints are added.
6. If the tool runs in continue mode:

  1. Optionally keep creating lines.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

Polyline Arc From Center Sketcher Sketcher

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
