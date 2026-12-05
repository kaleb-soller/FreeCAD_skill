# Draft SelectGroup
<!-- source: https://wiki.freecad.org/Draft_SelectGroup | version: 26.3 | category: User_Documentation -->

AddNamedGroup AddToLayer Draft

| Draft SelectGroup |
| Menu location |
|---|
| Utilities → Select Group Utils → Select Group |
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
| Std Group, Draft AddToGroup, Draft AddConstruction, Draft AutoGroup |
|  |

## Description

The **Draft SelectGroup** command selects the contents of selected Std Groups or group-like BIM objects. For selected non-group objects, the contents of the group they are in is selected.

## Usage

1. Select one or more objects that are inside groups, and/or select one or more groups.
2. There are several ways to invoke the command:

  - Draft: Press the Select Group button.
  - Draft: Select the **Utilities →  Select Group** option from the menu, or from the Tree View or 3D View context menu.
  - BIM: Select the **Utils →  Select Group** option from the menu.

3. The contents of the groups is selected.

## Notes

- For more information about organizing your model see Document structure and Arch tutorial.

AddNamedGroup AddToLayer Draft Draft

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
