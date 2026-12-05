# Draft Pattern
<!-- source: https://wiki.freecad.org/Draft_Pattern | version: 26.3 | category: User_Documentation -->

Constrain Preferences Draft

## Description

Draft objects with a Data**Make Face** property can display an SVG pattern instead of a solid face color.

An ellipse and a polygon with an SVG pattern

## Usage

1. Make sure the objects are closed and planar, and do not self-intersect:

  - To close a Draft Wire, a Draft BSpline, a Draft CubicBezCurve or a Draft BezCurve set its Data**Closed** property to `true`.
  - To close a Draft Circle or a Draft Ellipse set its Data**First Angle** and Data**Last Angle** properties to the same value.

2. Select the objects.
3. Switch to the **View** tab of the Property View.
4. The View**Display Mode** must be set to `Flat Lines`.
5. Select a View**Pattern**.
6. Optionally change the View**Pattern Size**. Note that a higher value results in a denser pattern.
7. The pattern is not displayed when the objects are selected. Deselect them to check the result.
8. Optionally reselect the objects to change the pattern properties.

## Available patterns

- aluminium
- brick01
- concrete
- cross
- cuprous
- diagonal1
- diagonal2
- earth
- general_steel
- glass
- hatch45L
- hatch45R
- hbone
- line
- plastic
- plus
- simple
- solid
- square
- steel
- titanium
- wood
- woodgrain
- zinc

## Notes

- SVG patterns are stored in .SVG files. It is possible to use your own custom patterns. See Preferences.
- The patterns themselves are not saved in the FreeCAD document. Objects whose View**Pattern** cannot be found are displayed with a solid face color instead.

## Preferences

See also: Preferences Editor and Draft Preferences.

- To change the View**Pattern Size** used for new objects: **Edit → Preferences → Draft → Visual → SVG pattern size**.
- To specify a directory with addition SVG patterns: **Edit → Preferences → Draft → Visual → Additional SVG pattern location**.

Constrain Preferences Draft Draft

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
