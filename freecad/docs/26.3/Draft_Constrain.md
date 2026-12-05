# Draft Constrain
<!-- source: https://wiki.freecad.org/Draft_Constrain | version: 26.3 | category: User_Documentation -->

Snap Pattern Draft

## Description

Apart from entering coordinates or using snapping, there is a feature called constraining to help you draw accurately in the Draft Workbench and the BIM Workbench. For each subsequent point you can constrain the movement of the cursor to the X, Y, or Z direction of the working plane coordinate system. This can for example be used to create a perfectly vertical line.

Constraining is available with most Draft and BIM commands.

While the cursor is constrained the task panel locks the values that are not being modified

## Usage horizontal and vertical constraints

1. Choose a Draft or BIM command to create your geometry.
2. Pick a first point. A previous point is required.
3. Do one of the following:

  - For a horizontal constraint: move the cursor to the left or right of the previous point.
  - For a vertical constraint: move the cursor above or below the previous point.

4. Hold down Shift.
5. The cursor is now constrained.
6. Pick the next point.
7. If the command is still active: optionally release Shift to disable the constraint.
8. Always release Shift when the command is finished.

## Usage X, Y and Z constraints

1. Choose a Draft or BIM command to create your geometry.
2. Pick a first point. A previous point is required.
3. Press X, Y or Z to specify the direction.
4. The cursor is now constrained.
5. Pick the next point.
6. If the command is still active optionally do one of the following:

  - Press the same key to disable the constraint.
  - Press one of the two other keys to constrain in a different direction.

7. X, Y and Z constraints are automatically disabled when the command is finished.

## Notes

- Constraining can be combined with snapping.
- The Draft Offset command and Draft Trimex command use a different type of constraining, namely to restrict the operation to a certain segment.

## Preferences

See also: Preferences Editor and Draft Preferences.

- The default **Constrain modifier** key, Shift, can be changed: **Edit → Preferences → Draft → Grid and Snapping → Constrain modifier**.
- The **X**, **Y** and **Z** shortcuts can be changed: **Edit → Preferences → Draft → Interface → In-Command Shortcuts**.

Snap Pattern Draft Draft

- **Drafting:** Line, Polyline, Fillet, Arc, Arc From 3 Points, Circle, Ellipse, Rectangle, Polygon, B-Spline, Cubic Bézier Curve, Bézier Curve, Point, Facebinder, ShapeString, Hatch
- **Annotation:** Text, Dimension, Label, Annotation Styles, Annotation Scale
- **Modification:** Move, Rotate, Scale, Mirror, Offset, Trimex, Stretch, Clone, Array, Polar Array, Circular Array, Path Array, Path Link Array, Point Array, Point Link Array, Twisted Path Array, Twisted Path Link Array, Edit, Highlight Subelements, Join, Split, Upgrade, Downgrade, Convert Wire/B-Spline, Draft to Sketch, Set Slope, Flip Dimension, Shape 2D View, Force 2D View Update

---

- **Draft Tray:** Working Plane, Set Style, Toggle Construction Mode, AutoGroup
- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid

---

- **Miscellaneous:** Apply Current Style, New Layer, Manage Layers, New Named Group, SelectGroup, Add to Layer, Add to Group, Add to Construction Group, Toggle Wireframe, Working Plane Proxy, Heal, Show Snap Toolbar
- **Additional:** Constraining, Pattern, Preferences, Import Export Preferences, DXF/DWG, SVG, OCA, DAT
- **Context menu:**

  - **Most objects:** Edit
  - **Layer container:** Add New Layer, Reassign Properties of All Layers, Merge Layer Duplicates
  - **Layer:** Activate Layer, Reassign Properties of Layer, Select Layer Contents
  - **Text and label:** Open Links
  - **Wire:** Flatten
  - **Working plane proxy:** Save Camera View, Save Visibility of Objects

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
