# Sketcher CreateArc
<!-- source: https://wiki.freecad.org/Sketcher_CreateArc | version: 26.3 | category: User_Documentation -->

Line Arc From 3 Points Sketcher

| Sketcher CreateArc |
| Menu location |
|---|
| Sketch → Geometries → Arc From Center |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GA |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Sketcher CreateCircle |
|  |

## Description

The Sketcher CreateArc tool creates an arc from its center and its endpoints. introduced in 1.0: Or optionally from its endpoints and a point along the arc.

Arc created in Center mode with automatically applied constraints defined by entering all On-View-Parameters

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters. introduced in 1.0
 Dim-OVP = Dimensional On-View-Parameters. introduced in 1.0

1. There are several ways to invoke the tool:

  - Press the Arc From Center button.
  - Select the **Sketch → Geometries →  Arc From Center** option from the menu.
  - Right-click in the 3D View and select the ** Arc From Center** option from the context menu.
  - Use the keyboard shortcut: G then A.

2. The cursor changes to a cross with the current tool mode icon.
3. The **Arc Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
4. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Center**:

    1. Pick the center of the arc. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the start point of the arc, this also defines the radius. Or with Dim-OVP: enter the radius and/or start angle of the arc. The angle is relative to the X-axis of the sketch. No constraint is created for this angle.
    3. Pick the endpoint of the arc. Or with Dim-OVP: enter the aperture angle of the arc.

  - **3 rim points**: introduced in 1.0

    1. Pick the start and end points of the arc. Or with Pos-OVP: enter their X- and/or Y-coordinates.
    2. Pick another point to define the radius. Or with Pos-OVP: enter its X- and/or Y-coordinate. No constraints are created for this point.

5. The arc is created and applicable Pos-OVP and Dim-OVP based constraints are added.
6. If the tool runs in continue mode:

  1. Optionally keep creating arcs.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Notes

- An arc has 5 degrees of freedom (DoF). Constraining its end points and its center to other existing and static points with coincident constraints would need 3×2=6 DoF. To avoid over-constraining, 2 points of the arc can be coincident to these existing points, but the last constraint needs to consume only one DoF. It can be a horizontal or vertical constraint for example. If both end points have coincident constraints, applying a radius dimension or equal constraint to define the radius of the arc can also work.

Line Arc From 3 Points Sketcher Sketcher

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
