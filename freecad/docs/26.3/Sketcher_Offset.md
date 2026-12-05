# Sketcher Offset
<!-- source: https://wiki.freecad.org/Sketcher_Offset | version: 26.3 | category: User_Documentation -->

Scale Mirror Sketcher

| Sketcher Offset |
| Menu location |
|---|
| Sketch → Sketcher Tools → Offset |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| ZT |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher Offset tool creates equidistant edges around selected edges.

Equidistant edges around a closed (O) and an open (U) construction polyline

## Usage

See also: Drawing aids.

Dim-OVP = Dimensional On-View-Parameters.

1. Select one or more lines, circles and/or circular arcs. introduced in 1.1: External geometry can also be selected.
2. There are several ways to invoke the tool:

  - Press the Offset button.
  - Select the **Sketcher → Sketcher Tools →  Offset** option from the menu.
  - Right-click in the 3D View and select the ** Offset** option from the context menu.
  - Use the keyboard shortcut: Z then T.

3. The cursor changes to a cross with the tool icon.
4. The **Offset Parameters** section is added at the top of the Sketcher Dialog.
5. Optionally press the U key or check the **Delete original geometries** checkbox to only keep the new outline.
6. Optionally press the J key or check the **Add offset constraint** checkbox to add a dimensional constraint between the offset outline and the original geometry.
7. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Arc**
  - **Intersection**

8. Pick a point to define the offset distance. Or with Dim-OVP: enter this distance.
9. The geometry is created and if **Add offset constraint** has been selected a dimensional constraint is added.

## Limitations

This tool has certain limitations, mainly due to OCC issues:

- The following types of geometry are currently unsupported: ellipses, B-splines, hyperbolas and parabolas.
- Offsetting a single line can yield unexpected results.
- Open profiles are offset on both sides, creating a closed contour.

Scale Mirror Sketcher Sketcher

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
