# Sketcher Projection
<!-- source: https://wiki.freecad.org/Sketcher_Projection | version: 26.3 | category: User_Documentation -->

Extend Edge External Intersection Sketcher

| Sketcher Projection |
| Menu location |
|---|
| Sketch → Sketcher Tools → External Projection |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GX |
| Introduced in version |
|---|
| 1.1 |
| See also |
|---|
| Sketcher ConstructionMode |
|  |

## Description

The Sketcher Projection tool (introduced in 1.1) creates a perpendicular projection of edges and/or vertices belonging to objects outside the sketch onto the sketch plane. The projected geometry is called "external geometry". It stays parametrically linked to its source objects. External geometry is marked with a dedicated color (default magenta). It can be defining geometry that is visible outside the sketch or construction geometry that is not visible outside the sketch.

## Usage

1. There are several ways to invoke the tool:

  - Press the External Projection button.
  - Select the **Sketcher → Sketcher Tools →  External Projection** option from the menu.
  - Right-click in the 3D View and select the ** External Projection** option from the context menu.
  - Use the keyboard shortcut: G then X.

2. The cursor changes to a cross with the tool icon.
3. Select one or more external faces, edges and/or vertices. See Notes.
4. External geometry is created.
5. This tool always runs in continue mode: optionally keep selecting external faces, edges and/or vertices.
6. To finish, right-click or press Esc, or start another geometry or constraint creation tool.

## Notes

- All edges of a face are projected onto the sketch plane.
- The global coordinates of the projected elements depend on the position of the external objects and the sketch plane. Moving the sketch along its plane will change the local (sketch) coordinates of the elements, but not their global coordinates.
- External geometry is created as defining geometry or construction geometry according to the status of the Toggle Construction Geometry tool. This tool can also be used to toggle the mode of individual edges. Check the **Edit → Preferences → Sketcher → General → Always add external geometry as construction** option to ignore the status of this tool and always add external geometry as construction geometry.
- introduced in 26.3: Dimension and constraint tools can automatically create projected external geometry. See Sketcher Workbench.

Extend Edge External Intersection Sketcher Sketcher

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
