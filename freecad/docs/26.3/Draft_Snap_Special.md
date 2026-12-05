# Draft Snap Special
<!-- source: https://wiki.freecad.org/Draft_Snap_Special | version: 26.3 | category: User_Documentation -->

Snap Parallel Snap Near Draft

| Draft Snap Special |
| Menu location |
|---|
| Snapping → Snap Special |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| Draft Snap, Draft Snap Lock |
|  |

## Description

The **Draft Snap Special** option snaps to special points defined by the object and (introduced in 26.3) to B-spline knots. The objects with special points are Arch Walls, Arch Structures and Arch Equipment.

Snapping the second point of a line to a special point of an Arch Wall, which is a vertex of its Base object

## Usage

For general information about snapping see Draft Snap.

1. Make sure snapping is enabled. See Draft Snap Lock.
2. If **Draft Snap Special** is not active do one of the following:

  - Press the Snap Special button in the Draft Snap toolbar.
  - Draft: Hold down the  button in the Draft Snap Widget and in the menu that opens select the ** Snap Special** option.
  - BIM: Select the **Snapping →  Snap Special** option from the menu, or from the 3D View context menu.

3. Choose a Draft or BIM command to create your geometry.
4. Note that you can also change snap options while a command is active.
5. Move the cursor over an object with special points or a B-spline.
6. The object is highlighted.
7. If a special point or a B-spline knot is found the point is marked and the  icon is displayed near the cursor.
8. If the object has multiple special points or knots: optionally move the cursor closer to another special point or knot.
9. Click to confirm the point.

## Supported special points

- The vertices of the Data**Base** object of Arch Walls.
- The Data**Placement** point of Arch Structures.
- The Data**Snap Points** of Arch Equipment.

## Preferences

See Draft Snap.

Snap Parallel Snap Near Draft Draft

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
