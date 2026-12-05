# Draft Snap WorkingPlane
<!-- source: https://wiki.freecad.org/Draft_Snap_WorkingPlane | version: 26.3 | category: User_Documentation -->

Snap Grid Snap Dimensions Draft

| Draft Snap WorkingPlane |
| Menu location |
|---|
| Snapping → Snap Working Plane |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Draft Snap, Draft Snap Lock, Draft SelectPlane |
|  |

## Description

The **Draft Snap WorkingPlane** option projects snap points onto the current working plane. It can only be used in combination with another snap option.

Snapping the second point of a line to the projected endpoint of an edge

## Usage

For general information about snapping see Draft Snap.

1. Optionally change the working plane.
2. Make sure snapping is enabled. See Draft Snap Lock.
3. If **Draft Snap WorkingPlane** is not active do one of the following:

  - Press the Snap Working Plane button in the Draft Snap toolbar.
  - Draft: Press the Snap Working Plane button in the Draft Snap Widget.
  - BIM: Select the **Snapping →  Snap Working Plane** option from the menu, or from the 3D View context menu.

4. Make sure at least one other snap option is active.
5. Choose a Draft or BIM command to create your geometry.
6. Note that you can also change snap options while a command is active.
7. Move the cursor over the object you want to snap to.
8. The object is highlighted.
9. If a snap point is found it is projected onto the working plane where it is marked.
10. Click to confirm the point.

## Preferences

See Draft Snap.

Snap Grid Snap Dimensions Draft Draft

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
