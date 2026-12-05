# Draft AddToGroup
<!-- source: https://wiki.freecad.org/Draft_AddToGroup | version: 26.3 | category: User_Documentation -->

AddToLayer AddConstruction Draft

| Draft AddToGroup |
| Menu location |
|---|
| Utilities → Add to Group |
| Workbenches |
|---|
| Draft |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Std Group, Draft AddNamedGroup, Draft AddConstruction, Draft AutoGroup |
|  |

## Description

The **Draft AddToGroup** command adds objects to a Std Group or a group-like BIM object. It can also ungroup objects.

## Usage

1. Select one or more objects.
2. There are several ways to invoke the command:

  - Press the Add to Group button.
  - Select the **Utilities →  Add to Group** option from the menu, or from the Tree View or 3D View context menu.

3. A menu is displayed near the cursor. Do one of the following:

  - Select ** Ungroup** to remove the objects from the group they are in.
  - Select the group you want to add the objects to.
  - Select ** Add to New Group** to add the objects to a new group:

    1. The **New Group** dialog box opens. introduced in 1.1
    2. Enter a **Group name**.
    3. Press the OK button.

## Notes

- Objects can also be moved to a group by drag and dropping them on the group in the Tree View.
- This command can be used to move objects to the Draft construction group, but, contrary to the Draft AddConstruction command, it does not apply the construction geometry color.
- For more information about organizing your model see Document structure and Arch tutorial.

AddToLayer AddConstruction Draft Draft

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
