# Arch Axis
<!-- source: https://wiki.freecad.org/Arch_Axis | version: 26.3 | category: User_Documentation -->

Leader AxisSystem BIM

| Arch Axis |
| Menu location |
|---|
| Annotation → Axis Tools → Axis |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| AX |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Arch AxisSystem, Arch Grid |
|  |

## Description

The Arch Axis tool allows you to place a series of axes in the current document. The distance and the angle between axes is customizable, as well as the numbering style. The axes serve mainly as references to snap objects onto, but can also be used together with Arch AxisSystems. They can also be referenced by other Arch objects to create parametric arrays, for example of beams or columns. Arch Grids can also be used in places of axes.

Two axes objects positioned perpendicularly to each other to create a grid

## Usage

1. Press the Axis button, or press A then X keys.
2. Move/rotate the axes system to the desired position.
3. Enter edit mode by double-clicking the axes system in the Tree View to adjust its settings like number of axes, distances and angles between axes.

## Options

- Each axis in the series has its own distance and angle in relation to the previous axis. This allows to do very complex systems such as non-orthogonal systems, polar systems or any kind of non-uniform system.
- Double-clicking the axis in the Tree View allows to edit the distances, angles and labels of each axis.
- Axes length, size of the bubbles and numbering styles are customizable directly via the axes system's properties.
- Each axis can also display a label, which is editable via the task panel dialog.

## Properties

- Data**Length**: The length of the axes.
- Data**Limit**: If greater than zero, each axis will be represented as two lines of the given length instead of one continuous line.
- View**Bubble Size**: The size of the axis bubbles.
- View**Numeration style**: How the axes are numbered: 1,2,3, A,B,C, etc.
- View**Bubble Position**: Where the bubble is placed on the axis: At start point, endpoint, both or none.
- View**Font Name**: A font to draw the bubble number and/or labels.
- View**Font Size**: The size of the label text only (bubble text is controlled by the bubble size).
- View**Show Labels**: Turns the display of the label texts on/off.

## Use as section mark

By setting the **Bubble Position** property to **Arrow left/right** or **Bar left/right**, the axis will display a filled arrow or bar instead of the bubble, so it can be used as a section mark.

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Axis tool can be used in macros and from the Python console by using the following function:

```
Axes = makeAxis(num=5, size=1000, name="Axes")

```

- Creates an `Axes` object from the given number (`num`) of axes, and `size`, the interval between each axis.

Example:

```
import Draft, Arch

Axes = Arch.makeAxis(5, 1000)

Axes.ViewObject.LineWidth = 3
Axes.ViewObject.BubbleSize = 200
Axes.ViewObject.FontSize = 150

Axes2 = Arch.makeAxis(6, 500)

Axes2.ViewObject.LineWidth = 2
Axes2.ViewObject.BubbleSize = 200
Axes2.ViewObject.FontSize = 150
Axes2.ViewObject.NumberingStyle = "A,B,C"
FreeCAD.ActiveDocument.recompute()

Axes2.Length = 6000
Draft.rotate(Axes2, -90)
Draft.move(Axes2, FreeCAD.Vector(-1000, 2500, 0))
FreeCAD.ActiveDocument.recompute()

```

Leader AxisSystem BIM BIM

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
