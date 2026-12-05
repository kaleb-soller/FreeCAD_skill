# Sketcher CreatePolyline
<!-- source: https://wiki.freecad.org/Sketcher_CreatePolyline | version: 26.3 | category: User_Documentation -->

Point Line Sketcher For the old version (1.1 and below) of the polyline tool see Sketcher CreatePolylineLegacy.

| Sketcher CreatePolyline |
| Menu location |
|---|
| Sketch → Geometries → Polyline |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GM |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| Sketcher CreateLine |
|  |

## Description

The Sketcher CreatePolyline tool creates a series of line and arc segments connected by their endpoints. The tool has a fillet option.

Polyline being created with Pos-OVP and Dim-OVP parameters

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters
 Dim-OVP = Dimensional On-View-Parameters.

1. There are several ways to invoke the tool:

  - Press the Polyline button.
  - Select the **Sketch → Geometries →  Polyline** option from the menu.
  - Right-click in the 3D View and select the ** Polyline** option from the context menu.
  - Use the keyboard shortcut: G then M.

2. The cursor changes to a cross with the tool icon.
3. The **Polyline Parameters** section is added at the top of the Sketcher Dialog.
4. Optionally press the F key or click the **Fillet** checkbox to toggle the fillet option. If this option is selected a fillet is created between a new segment and its previous segment if possible.
5. The modes of the tool require a previous segment. Do one of the following:

  - Create a line segment:

    1. Pick the start point of the line segment. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    2. Pick the endpoint of the line segment. Or with Dim-OVP: enter the length and/or angle of the line segment. The angle is relative to the X-axis of the sketch.

  - Pick the endpoint of an existing line or arc segment (Auto constraints must be enabled).

6. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Line**:

    1. Pick the endpoint of the line segment. Or with Dim-OVP: enter the length and/or angle of the line segment. The angle is relative to previous segment. Multiples of 90° do not have to be entered, they are automatically detected and result in geometric constraints. If the **Show directional autoconstraint helpers** preference is selected (default), you can also snap to a directional helper line.

  - **Arc**:

    1. The path of the cursor after leaving the endpoint of the previous segment determines the start direction of the arc (tangential smooth, tangential sharp, perpendicular left, perpendicular right). Move the cursor back over the endpoint and try again if the direction is not correct.
    2. Pick the endpoint of the arc segment. Or with Dim-OVP: enter the radius and/or aperture angle of the arc segment.

7. Optionally repeat the previous step to create more segments.
8. To finish the input do one of the following:

  - Snap to the start point to create a closed polyline.
  - Right-click or press Esc to create an open polyline.

9. The polyline segments have been created and applicable geometric constraints, and Pos-OVP and Dim-OVP based constraints have been added.
10. If the tool runs in continue mode:

  1. Optionally keep creating polylines.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

Point Line Sketcher Sketcher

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
