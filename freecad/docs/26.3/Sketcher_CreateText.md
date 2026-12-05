# Sketcher CreateText
<!-- source: https://wiki.freecad.org/Sketcher_CreateText | version: 26.3 | category: User_Documentation -->

This is an experimental feature that may change in future versions. Periodic B-Spline From Knots Toggle Construction Geometry Sketcher

| Sketcher CreateText |
| Menu location |
|---|
| Sketch → Geometries → Text |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GT |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher CreateText tool creates text geometry controlled by a text constraint.

## Usage

See also: Drawing aids.

Pos-OVP = Positional On-View-Parameters. introduced in 1.0

1. There are several ways to invoke the tool:

  - Press the Text button.
  - Select the **Sketch → Geometries →  Text** option from the menu.
  - Right-click in the 3D View and select the ** Text** option from the context menu.
  - Use the keyboard shortcut: G then T.

2. The cursor changes to a cross with the tool icon.
3. The **Text Parameters** section is added at the top of the Sketcher Dialog.
4. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Width**:

    1. Optionally select a different **Font** from the dropdown list.
    2. Optionally enter a **Text**.
    3. Pick a start point. Or with Pos-OVP: enter its X- and/or Y-coordinate.
    4. Pick an end point. Or with Pos-OVP: enter the length and/or angle of the text.

  - **Height**:

    1. Optionally select a different **Font** from the dropdown list.
    2. Optionally enter a **Text**.
    3. Pick a start point (bottom). Or with Pos-OVP: enter its X- and/or Y-coordinate.
    4. Pick an end point (top). Or with Pos-OVP: enter the height and/or angle of the text.

5. The text is created and applicable Pos-OVP based constraints are added.
6. If the tool runs in continue mode:

  1. Optionally keep creating texts.
  2. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Editing

1. The sketch must be in edit mode.
2. Double-click the text in the 3D View or in the **Elements** section of the Sketcher Dialog.
3. The **Edit Text** dialog opens.
4. Change the **Text**, **Font**, **Height** and/or **Width**.
5. Press OK button.

Periodic B-Spline From Knots Toggle Construction Geometry Sketcher Sketcher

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
