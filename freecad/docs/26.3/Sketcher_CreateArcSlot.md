# Sketcher CreateArcSlot
<!-- source: https://wiki.freecad.org/Sketcher_CreateArcSlot | version: 26.3 | category: User_Documentation -->

Slot B-Spline Sketcher

| Sketcher CreateArcSlot |
| Menu location |
|---|
| Sketch → Geometries → Arc Slot |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GS2 |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Sketcher CreateSlot |
|  |

## Description

The Sketcher CreateArcSlot tool creates an arc slot, a closed polyline consisting of two parallel concentric arcs closed by two semicircles or two radial straight lines.

Arc slot with arc ends (left) and flat ends (right)

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters.
 Dim-OVP = Dimensional On-View-Parameters.

1. There are several ways to invoke the tool:

  - Press the Arc Slot button.
  - Select the **Sketch → Geometries →  Arc Slot** option from the menu.
  - The keyboard shortcut: G then S, then 2.

2. The cursor changes to a cross with the tool icon.
3. The **Arc Slot Parameters** section is added at the top of the Sketcher Dialog.
4. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Arc ends**:

    1. Pick the center of the arc slot. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the center of the first semicircle, this also defines the radius of the (virtual) centerline of the slot. Or with Dim-OVP: enter the radius and/or start angle of the slot. The angle is relative to the X-axis of the sketch. No constraint is created for this angle.
    3. Pick the center of the second semicircle. Or with Dim-OVP: enter the aperture angle of the centerline arc.
    4. Pick a point to define the radius of the semicircles. Or with Dim-OVP: enter this radius.

  - **Flat ends**:

    1. Pick the center of the arc slot. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the start point of the first arc, this also defines its radius. Or with Dim-OVP: enter the radius and/or start angle of the first arc. The angle is relative to the X-axis of the sketch. No constraint is created for this angle.
    3. Pick the end point of the first arc. Or with Dim-OVP: enter the aperture angle of the arc.
    4. Pick a point to define the width of the slot. Or with Dim-OVP: enter this width.

5. The slot is created and applicable Pos-OVP and Dim-OVP based constraints are added.
6. If the tool runs in continue mode:

  1. Optionally keep creating slots.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Notes

- The points picked to define either the radius of the semicircles or the offset of inner and outer arcs don't have to touch the geometry, the distance from the cursor to the slot center actually controls the value.
- In **Arc ends** mode the first radius applies to a virtual center arc, while it applies to one of the outline arcs in **Flat ends** mode.
- If the entered width value in **Flat ends** mode is positive the constrained arc becomes the inner arc, for a negative value it becomes the outer arc.

Slot B-Spline Sketcher Sketcher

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
