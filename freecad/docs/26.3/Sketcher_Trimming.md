# Sketcher Trimming
<!-- source: https://wiki.freecad.org/Sketcher_Trimming | version: 26.3 | category: User_Documentation -->

Chamfer Split Edge Sketcher

| Sketcher Trimming |
| Menu location |
|---|
| Sketch → Sketcher Tools → Trim Edge |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GT |
| Introduced in version |
|---|
| 0.12 |
| See also |
|---|
| Sketcher Split, Sketcher Extend |
|  |

## Description

The Sketcher Trimming tool trims an edge at the nearest intersections with other edges. If the selected edge does not intersect other edges it is deleted.

## Usage

See also: Drawing aids.

1. There are several ways to invoke the tool:

  - Press the Trim Edge button.
  - Select the **Sketcher → Sketcher Tools →  Trim Edge** option from the menu.
  - Right-click in the 3D View and select the ** Trim Edge** option from the context menu.
  - Use the keyboard shortcut: G then T.

2. If there is a previous selection it is cleared. The tool does not accept a pre-selection.
3. The cursor changes to a cross with the tool icon.
4. The **Trimming Parameters** section (introduced in 26.3) is added at the top of the Sketcher Dialog.
5. Optionally press the U key or check the **Include axes** checkbox to also consider the X- and Y-axis of the sketch as trim boundaries. introduced in 26.3
6. There are two modes:

  - Single-click trim:

    1. Move the cursor over a portion of an edge to be trimmed.
    2. The edge is highlighted and the trim points are marked with temporary circles.
    3. Click to confirm.
    4. The edge is trimmed at the marked points.

  - Hold-and-drag trim: introduced in 1.0

    1. Hold down the left mouse button.
    2. Move the cursor over portions of edges to be trimmed.
    3. Trimming occurs immediately.
    4. Release the left mouse button.

7. If a portion is cut out, existing applicable constraints are transferred to the resulting new edge. Point-on-object constraints are added between the endpoint(s) of the trimmed edge and the cutting edge(s).
8. This tool always runs in continue mode: optionally keep trimming edges.
9. To finish, click in an empty area in the 3D View, right-click or press Esc, or start another geometry or constraint creation tool.

Chamfer Split Edge Sketcher Sketcher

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
