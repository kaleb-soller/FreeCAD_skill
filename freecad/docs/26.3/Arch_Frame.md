# Arch Frame
<!-- source: https://wiki.freecad.org/Arch_Frame | version: 26.3 | category: User_Documentation -->

Roof Fence BIM

| Arch Frame |
| Menu location |
|---|
| 3D/BIM → Frame |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| FR |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Arch Frame** tool is used to build all kinds of frame objects based on a profile and a layout. The profile is extruded along the edges of the layout, which can be any 2D object such as a sketch, or a Draft object. It is especially useful to create railings, or frame walls. Frame objects can then easily be turned into wall or structure objects.

Frame object created from a Draft OrthoArray of a Draft Line, using a Draft Circle as profile

## Usage

1. Create a layout object and a profile object, for example with the Draft Workbench or the Sketcher Workbench.
2. Select the layout object first, then, with Ctrl pressed, select the profile object.
3. Press the Frame button, or press F then R keys.

## Options

- The frame object can be placed at a certain distance from the layout object, by setting its Offset property.
- The profile will be copied at the base of each edge of the layout object, then extruded along it. You can control how the profile is placed at the base of each edge with the Align and Rotation properties.

## Properties

An Arch Frame object shares the common properties and behaviors of all Arch Components.

### Data

Component

- Data**Base** (`Link`): The layout this frame is based on.

For the other properties in the group see Arch Component.

Frame

- Data**Align** (`Bool`): Specifies if the profile must be rotated to have its normal axis aligned with each edge.
- Data**Base Point** (`Integer`): Zero-based index indicating the crossing point of the path on the profile:

  - `0`: The **Base** of the **Placement** of the profile. This point is also used in case of an invalid index.
  - `1`: The midpoint of the 1st edge of the profile.
  - `2`: The endpoint of the 1st edge of the profile.
  - `3`: The midpoint of the 2nd edge of the profile.
  - `4`: The endpoint of the 2nd edge of the profile.
  - …
  - `n*2-1`: The midpoint of the nth edge of the profile.
  - `n*2`: The endpoint of the nth edge of the profile.

- Data**Edges** (`Enumeration`): The type of edges to consider. The options are:

  - `All edges`
  - `Vertical edges`
  - `Horizontal edges`
  - `Bottom horizontal edges`: Based of the global Z-coordinate of the center of mass of the edge.
  - `Top horizontal edges`: Idem.

- Data**Fuse** (`Bool`): If true, overlapping solids are fused.
- Data**Offset** (`VectorDistance`): An optional distance between the layout object and the frame object.
- Data**Profile** (`Link`): The profile this frame is based on.
- Data**Profile Placement** (`Placement`): An optional additional placement to add to the profile before extruding it. Only the **Rotation** of the **Placement** is used. Ignored if Data**Align** is `true`.
- Data**Rotation** (`Angle`): The rotation of the profile around its extrusion axis.

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Frame tool can be used in macros and from the Python console by using the following function:

```
Frame = makeFrame(baseobj, profile)

```

- Creates a `Frame` object from the given `baseobj` and `profile`.

  - `baseobj` is any object containing wires, like a Draft Wire, or a Draft OrthoArray with a collection of them.
  - `profile` is an extrudable 2D object containing faces or closed wires.

Example:

```
import Draft, Arch

Line = Draft.makeLine(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 2000))
baseobj = Draft.makeArray(Line, FreeCAD.Vector(1000, 0, 0), FreeCAD.Vector(0, 1, 0), 6, 1)

profile = Draft.makeCircle(200)
Frame = Arch.makeFrame(baseobj, profile)
FreeCAD.ActiveDocument.recompute()

```

Roof Fence BIM BIM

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
