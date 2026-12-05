# Sketcher CreateFillet
<!-- source: https://wiki.freecad.org/Sketcher_CreateFillet | version: 26.3 | category: User_Documentation -->

Toggle Constraint Chamfer Sketcher

| Sketcher CreateFillet |
| Menu location |
|---|
| Sketch → Sketcher Tools → Fillet |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GFF |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher CreateFillet tool creates a fillet between two non-parallel edges. introduced in 1.0: The tool can also create a chamfer.

introduced in 1.0: If two edges connected by a coincident constraint are filleted or chamfered, the corner point can optionally be preserved. The tool then adds a point object that has a point-on-object constraint with both edges. Constraints connected to the corner point are transferred to the new point object. 1.1 and below: The edges must be straight.

## Usage

See also: Drawing aids.

1. There are several ways to invoke the tool:

  - Press the Fillet button.
  - Select the **Sketcher → Sketcher Tools →  Fillet** option from the menu.
  - Right-click in the 3D View and select the ** Fillet** option from the context menu.
  - Use the keyboard shortcut: G then F, then F.

2. If there is a previous selection it is cleared. The tool does not accept a pre-selection.
3. The cursor changes to a cross with the current tool mode icon.
4. The **Fillet/Chamfer Parameters** section (introduced in 1.0) is added at the top of the Sketcher Dialog.
5. Optionally press the U key or uncheck the **Preserve corner** checkbox to disable that option. introduced in 1.0
6. Optionally press the M key or select from the dropdown list in the parameters section to change the tool mode:

  - **Fillet**
  - **Chamfer**

7. Do one of the following:

  - Pick a point with a coincident constraint connecting two non-parallel straight edges. introduced in 1.1: Any construction geometry meeting at the same point is ignored.
  - Pick two non-parallel edges. Either edge can be a straight line, an arc, an elliptical arc, a hyperbolic arc or a parabolic arc. B-splines are currently not supported.

8. The fillet or chamfer is created, including a point object in case of a preserved corner. For a chamfer a construction geometry arc is also created.
9. This tool always runs in continue mode: optionally keep selecting points and/or edges.
10. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Notes

- The construction geometry arc of a chamfer is not visible outside the sketch. It cannot be deleted without breaking the geometry of the chamfer.
- Some (conic) curves may need to be trimmed before they can be filleted.
- The fillet radius depends on the selection method. If a coincident constraint connecting two straight edges is selected, the fillet radius is derived from the length of the shortest edge. If two edges are selected the radius is the distance from the first clicked point to the (extended) intersection of the edges.

Toggle Constraint Chamfer Sketcher Sketcher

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
