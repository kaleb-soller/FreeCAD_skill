# BIM Views
<!-- source: https://wiki.freecad.org/BIM_Views | version: 26.3 | category: User_Documentation -->

Nudge Preferences BIM

| BIM Views |
| Menu location |
|---|
| *None* |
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
| *None* |
|  |

## Description

The **BIM Views Manager** is a dockable window that opens below the normal Tree View, that contains all the Building Parts and Working Plane Proxies of your model in the top part. Drawing Views and TechDraw Pages are listed in the bottom part.

The aim of this window is to allow you to quickly access your levels and working plane configurations, without the need to navigate the tree to find them. It also enables accessing existing pages and drawings.

The BIM Views Manager

## Usage

The BIM Views Manager will show all the levels (building parts) and working plane proxies of your document. It can be docked anywhere in the FreeCAD interface or be left in a standalone window. Building Parts will also show their level (the Z-coordinate of their placement).

- Clicking the **BIM Views Manager** button in the Status Bar shows or hides the BIM Views Manager.

### Top part

- Clicking any entry selects the corresponding object.
- Double-clicking the **Elevation** (1.1 and below: **Level**) or the **Height** (introduced in 26.3) of a level allows you to edit it.
- Double-clicking the name of any object sets the working plane to it and activates the object (introduced in 1.1). If the **Restore View** property of the object is set to True, and a view configuration has been stored in it, that viewpoint is also restored.
- The BIM Views Manager top half has a right-click context menu with the following options:

  - **Activate** activates a selected level.
  - **New Level Above** creates a new level.
  - **New Working Plane Proxy** creates a new working plane proxy.
  - **Delete** deletes a selected item.
  - **Toggle Visibility** turns a selected level on/off (same as the Space bar).
  - **Isolate** turns all levels off except the selected one.
  - **Save Camera View** stores the current view settings in the selected object, allowing to restore it if its **Restore View** property is set to True.
  - **Save Visibility of Objects** stores the current visibility of all objects in a selected working plane proxy, allowing to restore it if the **Restore State** property of the proxy is set to True. introduced in 26.3
  - **Rename** allows you to rename a selected object.

### Bottom part

- Double-clicking a drawing orients the 3D view to the drawing.
- Double clicking a page opens or activates the page tab.

Nudge Preferences BIM BIM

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
