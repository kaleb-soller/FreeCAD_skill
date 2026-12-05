# Draft SubelementHighlight
<!-- source: https://wiki.freecad.org/Draft_SubelementHighlight | version: 26.3 | category: User_Documentation -->

Edit Join Draft

| Draft SubelementHighlight |
| Menu location |
|---|
| Modification → Highlight Subelements |
| Workbenches |
|---|
| Draft |
| Default shortcut |
|---|
| HS |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Draft Move, Draft Rotate, Draft Scale |
|  |

## Description

The **Draft SubelementHighlight** command temporarily highlights selected objects, or the base objects of selected objects. It is intended to be used in conjunction with the subelement mode of the Draft Move command, the Draft Rotate command or the Draft Scale command. Currently subelement mode only works properly for Draft Lines and Draft Wires.

An Arch Wall whose base, a Draft Wire, has been highlighted

## Usage

1. Optionally select one or more Draft Lines or Draft Wires, or objects whose Data**Base** objects are Draft Lines or Draft Wires.
2. There are several ways to invoke the command:

  - Press the Highlight Subelements button.
  - Select the **Modification →  Highlight Subelements** option from the menu.
  - Use the keyboard shortcut: H then S.

3. If you have not yet selected an object: select an object in the 3D View.
4. The selected objects are made visible (if required), their View**Line Color** and View**Point Color** are changed to red, and their View**Point Size** is changed to `10`.
5. It is advisable to now deselect the existing selection, for example by clicking a random point in the 3D View.
6. Select one or more subelements, edges or points, of the objects that have been marked in red.
7. Invoke Draft Move, Draft Rotate or Draft Scale.
8. Toggle subelement mode in the task panel of that command by checking the **Modify subelements** checkbox.
9. Modify the selected sublements and complete the Draft modify command.
10. Press Esc to revert the temporary visual changes of the objects.

## Notes

- If objects have been highlighted with this command the temporary visual changes should be reverted before saving and reopening the file.
- Highlighted objects should not be copied if subelement mode is off. The temporary visual changes cannot be reverted for copies created in this manner.

Edit Join Draft Draft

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
