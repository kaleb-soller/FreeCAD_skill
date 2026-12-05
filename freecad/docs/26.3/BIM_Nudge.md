# BIM Nudge
<!-- source: https://wiki.freecad.org/BIM_Nudge | version: 26.3 | category: User_Documentation -->

Project Views BIM

| BIM Nudge |
| Menu location |
|---|
| Utils → Nudge → … |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Draft Move |
|  |

## Description

The **BIM Nudge** tools are a set of tools that incrementally move, rotate, or change the height of selected objects. For the rotation a fixed value of 45° is used. The other operations use a nudge distance.

The nudge distance can be set to a fixed value or to *Auto* mode, which automatically scales the nudge distance based on the current 3D View zoom level.

## Usage

1. Select one or more objects (not for Nudge Switch).
2. Use any of the keyboard shortcuts listed below.

## Nudge tools

*The shortcuts are for version 26.3.*

| Tool | Shortcut | Description |
|---|---|---|
| Nudge Switch | Alt+/ | Switches the nudge mode between *Auto* and fixed distance |
| Nudge Up | Alt+' | Moves the selection up on the working plane |
| Nudge Down | Alt+; | Moves the selection down on the working plane |
| Nudge Left | Alt+[ | Moves the selection left on the working plane |
| Nudge Right | Alt+] | Moves the selection right on the working plane |
| Nudge Rotate Left | Alt+, | Rotates the selection counterclockwise |
| Nudge Rotate Right | Alt+. | Rotates the selection clockwise |
| Nudge Extend | Alt+PgUp | Increases the height of objects in the selection |
| Nudge Shrink | Alt+PgDown | Decreases the height of objects in the selection |

## Nudge distance

The nudge distance is displayed in the BIM Status Bar at the bottom of the FreeCAD window. You can:

- Click the nudge value to change it manually.
- Enter a custom value in the current unit system.
- Set it to *Auto* to automatically scale based on the zoom level.

## Notes

- The center of rotation for the rotate tools is the center of the overall bounding box of the selected objects. The rotation axis is parallel to the Z-axis of the working plane.
- The extend and shrink tools only change objects that have a Data**Height** property.

Project Views BIM BIM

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
