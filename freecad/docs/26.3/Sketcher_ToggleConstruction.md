# Sketcher ToggleConstruction
<!-- source: https://wiki.freecad.org/Sketcher_ToggleConstruction | version: 26.3 | category: User_Documentation -->

Text Dimension Sketcher

| Sketcher ToggleConstruction |
| Menu location |
|---|
| Sketch → Geometries → Toggle Construction Geometry |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| GN |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher ToggleConstruction tool either toggles the geometry creation tools to/from construction mode, or toggles selected geometry to/from construction geometry.

Construction geometry is marked with a dedicated color (default blue) and (introduced in 1.0) linetype. Construction geometry is not visible outside the sketch, it is intended to help define constraints and other geometry inside the sketch itself. Construction lines can however be used as a rotation axis by PartDesign Revolution.

## Usage

### Toggle tools

1. Make sure there is no selection.
2. There are several ways to invoke the tool:

  - Press the Toggle Construction Geometry button.
  - Select the **Sketch → Geometries →  Toggle Construction Geometry** option from the menu.
  - Right-click in the 3D View and select the ** Toggle Construction Geometry** option from the context menu.
  - Use the keyboard shortcut: G then N.

3. The mode of the geometry creation tools is toggled:

  - In normal mode their menu and toolbar icons are white, and they create regular geometry (default color white). The icon of this tool is then: .
  - In construction mode their menu and toolbar icons are blue, and they create construction geometry (default color blue). The icon of this tool is then: .

4. introduced in 26.3: During a FreeCAD session this mode is remembered per sketch.

### Toggle geometry

1. Select one or more elements in the sketch.
2. Invoke the tool as described above, or with the following additional option:

  - Right-click in the **Elements** section of the Sketcher Dialog and select the ** Toggle Construction Geometry** option from the context menu.

3. The selected elements are changed from normal geometry to construction geometry or vice versa. Their appearance changes accordingly.
4. The mode of the geometry creation tools is not changed.

Text Dimension Sketcher Sketcher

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
