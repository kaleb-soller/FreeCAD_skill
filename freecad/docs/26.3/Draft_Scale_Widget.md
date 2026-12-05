# Draft Scale Widget
<!-- source: https://wiki.freecad.org/Draft_Scale_Widget | version: 26.3 | category: User_Documentation -->

Tray Snap Widget Draft

## Description

The **Draft Scale Widget** can be used to specify the Draft annotation scale. This scale determines the View**Scale Multiplier** of new Draft Texts, Draft Dimensions and Draft Labels. The widget is only available in the Draft Workbench. It is an optional GUI element that is located in the Status Bar.

The Draft Scale Widget

## Usage

1. Press the x:x button in the Status Bar. The button displays the current annotation scale.
2. The scale menu opens.
3. Do one of the following:

  - Select one of the standard scales.
  - Select the **Custom** option:

    - In the dialog box that opens enter a custom scale using the `x:x` or the `x=x` format.
    - Press Enter or the OK button.

The menu of the widget

## Preferences

See also: Preferences Editor and Draft Preferences.

- The Draft Scale Widget is optional: **Edit → Preferences → Draft → Interface → Show the Draft Scale Widget in the Draft Workbench**.
- To change the annotation scale without the widget: change the **Scale multiplier** on the **Annotation** tab of the Draft SetStyle command. For a scale of `1:100` enter `100`.

## Notes

- See also: Draft SetStyle and Draft ApplyStyle.

Tray Snap Widget Draft Draft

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
