# Arch Nest
<!-- source: https://wiki.freecad.org/Arch_Nest | version: 26.3 | category: User_Documentation -->

Panel Sheet Structure BIM

| Arch Nest |
| Menu location |
|---|
| Utils → Panel Tools → Nest |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| Arch Panel, Arch Panel Sheet |
|  |

## Description

The **Arch Nest** tool allows to select a flat shape to be a container, and a series of other flat shapes to be organized inside the space defined by the container shape. This is typically needed for CNC operations, where you want to cut a series of pieces out of a base panel, and need to organize those pieces in the best possible compact way so they occupy less space on the panel.

The algorithm behind the Nest tool is in constant evolution, and is currently not fully optimized. In the future the performance of this tool should become much better.

*The image above shows a series of shapes before and after the nesting operation.*

## Usage

1. Select the **Utils → Panel Tools →  Nest** option from the menu.
2. Select an object to be the container. This object must be flat, and, at the moment, rectangular.
3. Click the Pick Selected button to use that object as the container.
4. Select a series of other flat objects that you wish to place inside the container. These objects must all be flat and in the same plane as the container.
5. Adjust desired options below.
6. Start the calculation process.
7. At the end of the calculation, click the Preview button to create a temporary preview of the result.
8. If you wish to apply the result (move and rotate the actual shapes into place), click OK.

Task panel of the Arch Nest tool

## Notes

- All objects must have a face
- At the moment the tool will only work with flat objects that all have the same orientation.
- At the moment, the container must be rectangular.
- At the moment, margin / spacing between the pieces is not implemented yet
- The calculation can take a lot of time with many objects. That will be optimized in the future

Panel Sheet Structure BIM BIM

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
