# Draft ToggleConstructionMode
<!-- source: https://wiki.freecad.org/Draft_ToggleConstructionMode | version: 26.3 | category: User_Documentation -->

SetStyle AutoGroup Draft

| Draft ToggleConstructionMode |
| Menu location |
|---|
| Utilities → Toggle Construction Mode |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| Draft: CM |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Draft AddConstruction, Draft AutoGroup |
|  |

## Description

The **Draft ToggleConstructionMode** command switches Draft construction mode on or off. If construction mode is on new Draft objects are placed in a dedicated group and given a predefined color. This feature is intended for, often temporary, construction geometry used to provide new snap points for creating other objects. When the construction geometry is no longer needed the construction group can easily be hidden or deleted.

Construction geometry, in blue, used to determine the center and radius of a circle

## Usage

1. There are several ways to invoke the command:

  - Press the  button in the Draft Tray. This button is depressed if Draft construction mode is currently on.
  - Draft: Select the **Utilities →  Toggle Construction Mode** option from the menu, or from the Tree View or 3D View context menu.
  - Draft: Use the keyboard shortcut: C then M.

2. The button in the Draft Tray is updated.

## Notes

- If Draft construction mode is switched on the active layer is ignored.

## Preferences

- To change the label of the construction group: **Edit → Preferences → Draft → General → Construction group label**.
- To change the color that is used: **Edit → Preferences → Draft → General → Construction geometry color**.

SetStyle AutoGroup Draft Draft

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
