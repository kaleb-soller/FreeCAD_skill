# Sketcher RectangularArray
<!-- source: https://wiki.freecad.org/Sketcher_RectangularArray | version: 26.3 | category: User_Documentation -->

Sketcher This tool is obsolete, it is not available in the standard GUI in 1.0 and above, but can still be added to a custom toolbar. Use Sketcher Translate instead.

| Sketcher RectangularArray |
| Menu location |
|---|
| Sketch → Sketcher tools → Rectangular array |
| Workbenches |
|---|
| Sketcher |
| Default shortcut |
|---|
| ZA |
| Introduced in version |
|---|
| 0.16 |
| See also |
|---|
| *None* |
|  |

## Description

The Sketcher Rectangular array command creates an array of selected sketcher elements.

## Usage

1. Select sketcher elements in task panel or in 3D view.
2. There are several ways to invoke the command:

  - Press the Rectangular array button.
  - Select the **Sketch → Sketcher tools →  Rectangular array** option from the menu.

3. Specify the options for the array in the dialog that opens.
4. Press the OK button.
5. Move the mouse in the 3D view towards the desired reference point.
By keeping Ctrl pressed, the angle to the reference point can be fixed in steps of 5°. introduced in 0.20
6. Left-click in the 3D view to create the array.
7. To set the distances between the array elements, edit the dimensional constraints of the array.

## Options

**Rectangular array** has the following options:

- **Colums**: The number of columns for the array.
- **Rows**: The number of rows for the array.
- **Equal vertical/horizontal spacing**: If the vertical distance between the array elements should be the same as the horizontal distance.
- **Constrain inter-element separation**: When this is checked, the distance between the array elements will be constrained.
If you for example only know that you need a 23 x 15 mm array, use this option to later be able to change these constraints to the dimensions you need.
- **Clone**: If selected, dimensional constraints are replaced by geometric constraints in the copies, so that any change in the original element is also reflected in the copies.

Sketcher Sketcher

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
