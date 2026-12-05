# Sketcher Symmetry
<!-- source: https://wiki.freecad.org/Sketcher_Symmetry | version: 26.3 | category: User_Documentation -->

Offset Remove Axes Alignment Sketcher

| Sketcher Symmetry |
| Menu location |
|---|
| Sketch → Sketcher Tools → Mirror |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| ZS |
| Introduced in version |
|---|
| 0.16 |
| See also |
|---|
| Sketcher MirrorSketch |
|  |

## Description

The Sketcher Symmetry creates mirrored copies of selected elements.

## Usage

See also: Drawing aids.

1. Select one or more edges and/or point objects. introduced in 1.1: External geometry can also be selected.
2. There are several ways to invoke the tool:

  - Press the Mirror button.
  - Select the **Sketch → Sketcher Tools →  Mirror** option from the menu.
  - The keyboard shortcut: Z then S.

3. The cursor changes to a cross with the tool icon.
4. The **Symmetry Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
5. Optionally press the U key or check the **Delete original geometries** checkbox to only keep the mirrored elements (introduced in 1.0).
6. Optionally press the J key or check the **Create symmetry constraints** checkbox to add a symmetric constraint between each original and mirrored point (introduced in 1.0). introduced in 26.3: This option is enabled by default.
7. Select a line or a sketch axis to define the symmetry line, or a point to define the symmetry point.
8. Mirrored copies are created. Constraints restricted to the selected elements are also processed.

  - If **Create Symmetry constraints** has been selected symmetric constraints are added. introduced in 26.3: To avoid overconstraining the sketch, coincident constraints are created instead for points that lie on the symmetry axis, and mirrored wires get coincident constraints where needed so they remain closed if the symmetry relation is later removed.
  - If **Delete original geometries** has been selected the original geometry is removed.

Offset Remove Axes Alignment Sketcher Sketcher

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
