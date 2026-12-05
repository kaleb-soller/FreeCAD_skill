# BIM Shape2DView
<!-- source: https://wiki.freecad.org/BIM_Shape2DView | version: 26.3 | category: User_Documentation -->

DrawingView Shape2DCut BIM

| BIM Shape2DView |
| Menu location |
|---|
| Annotation → Create 2D Views → Section View |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Arch SectionPlane, BIM DrawingView, BIM Shape2DCut, Draft Shape2DView |
|  |

## Description

The BIM Shape2DView tool creates a 2D projection of the selected objects on the XY-plane.

It is a specialized wrapper around the Draft Shape2DView tool, tailored for architectural workflows. While the Draft tool keeps the 2D projection in its original 3D position by default, the BIM tool explicitly forces the Data**InPlace** property to `false`. This strips the projection of its 3D spatial context, flattening it onto the global XY-plane (at Z=0).

This behavior is specifically designed to work with an Arch SectionPlane to generate 2D architectural drawings (such as floor plans and elevations) that can be easily grouped in a BIM DrawingView, exported to DXF/SVG, or inserted onto a TechDraw page. To generate the solid fills for intersected objects, use the companion BIM Shape2DCut tool.

For more info, see the typical BIM drawing workflow.

## Usage

### Projecting a Section Plane

This is the most common workflow for generating architectural views.

1. Select an existing Arch SectionPlane in the Tree View or the 3D View.
2. There are several ways to invoke the tool:

  - Press the Section View button.
  - Select the **Annotation → Create 2D Views →  Section View** option from the menu.
  - Use the keyboard shortcut: V then V.

3. A 2D projection of the objects seen by the section plane is created on the XY-plane. The 3D camera orientation is ignored; the projection relies entirely on the section plane's direction.

### Projecting a general object

1. Rotate the 3D View so that you are looking at the object from the exact direction you want to project it. The camera direction will dictate the projection vector.
2. Select one or more objects in the Tree View or the 3D View.
3. Invoke the tool as described above.
4. A 2D projection of the selected objects is created on the XY-plane.

## Notes

- **Automatic creation:** in most cases it is not necessary to invoke this command manually. Using the BIM DrawingView command on a Section Plane will automatically create this object and align it with the corresponding section cut.
- **Vertical sections and elevations:** when a vertical section plane is projected, the building's horizontal axis is mapped to the global X axis, and the building's vertical axis (height) is mapped to the global Y axis. This effectively lays the elevation down on the ground.

## Properties

See Draft Shape2DView.

The **BIM Shape2DView** tool alters the following default property of the created object:

- Data**InPlace** (`Bool`): Set to `false`.

DrawingView Shape2DCut BIM BIM

- **2D Drafting:** New Sketch, Line, Polyline, Rectangle, Arc, Arc From 3 Points, Circle, Ellipse, Polygon, B-Spline, Bézier Curve, Cubic Bézier Curve, Point, Fillet

---

- **3D/BIM:** Site, Building, Level, Space, Wall, Curtain Wall, Column, Beam, Slab, Door, Window, Covering, Pipe, Connector, Stairs, Roof, Panel, Frame, Fence, Truss, Equipment

  - **Reinforcement Tools:** Custom Rebar, Straight Rebar, U-Shape Rebar, L-Shape Rebar, Stirrup, Bent-Shape Rebar, Helical Rebar, Column Reinforcement, Beam Reinforcement, Slab Reinforcement, Footing Reinforcement
  - **Generic 3D Tools:** Profile, Box, Shape Builder, Facebinder, Objects Library, Component, External Reference

---

- **Annotation:** Aligned Dimension, Horizontal Dimension, Vertical Dimension, Text, Leader, Label, Hatch, Axis, Axis System, Grid, Section Plane, 2D Drawing, Section View, Section Cut, New Page, New View

---

- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid, Working Plane Front, Working Plane Top, Working Plane Side, Working Plane

---

- **Modify:** Move, Rotate, Scale, Mirror, Clone, Make Link, Unclone, Copy, Simple Copy, Compound, 2D Offset, Offset, Trimex, Join, Split, Stretch, Draft to Sketch, Edit, Upgrade, Downgrade, Add Component, Remove Component, Array, Path Link Array, Polar Array, Point Link Array, Cut With Plane, Extrude, Extrude Face, Union, Difference, Intersection

---

- **Manage:** BIM Setup, Setup Project, Manage Doors and Windows, Manage IFC Elements, Manage IFC Quantities, Manage IFC Properties, Manage Classification, Manage Layers, Material, Report, Schedule, Survey, Preflight Checks, Annotation Styles

---

- **Utils:** Move to Trash, Working Plane View, Select Group, Set Slope, Working Plane Proxy, Add to Construction Group, Split Mesh, Mesh to Shape, Select Non-Manifold Meshes, Remove Shape From BIM, Close Holes, Merge Walls, Check, Toggle IFC B-Rep Flag, Toggle Subcomponents, IFC Shape Diff, IFC Explorer, New IFC Spreadsheet, Image Plane, Rewire, Glue, Re-Extrude

  - **Panel Tools:** Panel, Panel Cut, Panel Sheet, Nest
  - **Structure Tools:** Structure, Structural System, Multiple Structures
  - **IFC Tools:** IFC Project, IFC File Diff, IFC Expand, Convert to IFC Project, IfcOpenShell Update
  - **Nudge:** Nudge Switch, Nudge Up, Nudge Down, Nudge Left, Nudge Right, Nudge Rotate Left, Nudge Rotate Right, Nudge Extend, Nudge Shrink

---

- **Additional:** Preferences, Fine tuning, Import Export Preferences, IFC, DAE, OBJ, JSON, 3DS, SHP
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
