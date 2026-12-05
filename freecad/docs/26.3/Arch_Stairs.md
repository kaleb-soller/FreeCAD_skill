# Arch Stairs
<!-- source: https://wiki.freecad.org/Arch_Stairs | version: 26.3 | category: User_Documentation -->

PipeConnector Roof BIM

| Arch Stairs |
| Menu location |
|---|
| 3D/BIM → Stairs |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| SR |
| Introduced in version |
|---|
| 0.14 |
| See also |
|---|
| *None* |
|  |

## Description

The Arch Stairs tool allows you to build several types of stairs automatically. Straight stairs (with or without a central landing) can be created from scratch. More complex stairs require base objects.

See the Stairs entry in wikipedia for a definition of the different terms used to describe parts of stairs.

Two constructed stairs, one with a massive structure and a landing, the other with a single stringer.

## Options

## Usage

1. Optionally select one or more base objects, for example Draft Lines, Draft Wires and Sketches:

  - Draft Wires or Sketches with two or more segments will be used to create landings. They must be on a plane parallel to the global XY-plane. For example, select a U-shaped wire for a half-turn landing and an L-shaped wire for a corner landing.
  - Draft Lines and Sketches with a single edge will be used to create flights.
  - If the vertices of all lines and wires have correct Z-coordinates, the created stairs will use this information. A Sketch (plane-parallel to the XY-plane) with a single edge, or a Draft Line without a delta Z will also work for a flight, the Height is then be used to construct the flight.
  - The base objects must be selected in the correct order starting with the bottom object.

2. Press the Stairs button, or press S, R keys.
3. Adjust the desired properties. Some parts of the stairs, such as the structure, might not appear immediately, if any of the properties makes it impossible, such as a structure thickness of 0.

Complex stairs based on a selection of lines and wired as shown on the left.
 In red the wires used for the landings at Z=1500mm, Z=3000mm and Z=4500mm.
 In black the lines connecting them used for the flights.

## Properties

An Arch Stairs object shares the common properties and behaviors of all Arch Components.

### Data

Segment and Parts

- Data**Abs Top** (`Vector`): (read-only) The absolute top level the stairs lead to.
- Data**Last Segment** (`Link`): Last segment (flight or landing) of an Arch Stairs connecting to this segment. The start level of the stairs will be the end level of this last segment.
- Data**Outline Left** (`VectorList`): The left outline of the stairs (read-only).
- Data**Outline Left All** (`VectorList`): The left outline of all segments of the stairs (read-only).
- Data**Outline Right** (`VectorList`): The right outline of the stairs (read-only).
- Data**Outline Right All** (`VectorList`): The right outline of all segments of the stairs (read-only).
- Data**Railing Height Left** (`Length`): Height of the left railing of the stairs or landing.
- Data**Railing Height Right** (`Length`): Height of the right railing of the stairs or landing.
- Data**Railing Left** (`LinkHidden`): The left railing object.
- Data**Railing Offset Left** (`Length`): Offset of the left railing from the edge of the stairs or landing.
- Data**Railing Offset Right** (`Length`): Offset of the right railing from the edge of the stairs or landing.
- Data**Railing Right** (`LinkHidden`): The right railing object.

Stairs

- Data**Align** (`Enumeration`): The alignment of the stairs on the baseline. Only used if a baseline is defined. Can be `Left`, `Right` or `Center`.
- Data**Height** (`Length`): The total height of the stairs. Only used if no baseline is defined, or if the baseline is horizontal. Ignored if Data**Riser Height Enforce** is non-zero.
- Data**Length** (`Length`): The total length of the stairs if no baseline is defined. Ignored if Data**Tread Depth Enforce** is non-zero.
- Data**Width** (`Length`): The width of the stairs.
- Data**Width of Landing** (`FloatList`): If the Data**Number Of Steps** is 1, the stairs object acts as a landing. When this is the case and the baseline is multi-segment, the width of the first segment of the landing follows the Data**Width**, and the widths of subsequent segments follow the list set here.

Steps

- Data**Blondel Ratio** (`Float`): (read-only) The calculated Blondel ratio. This ratio indicates comfortable stairs and should be between 62 and 64cm or 24.5 and 25.5in.
- Data**Landing Depth** (`Length`): The depth of the landing of the flight, if enabled in Data**Landings**. Defaults to the Data**Width** if 0.
- Data**Nosing** (`Length`): The size of the nosing.
- Data**Number Of Steps** (`Integer`): The numbers of steps (risers). Must be at least 2 for a single flight, and at least 4 for stairs with a central landing.
- Data**Riser Height** (`Length`): (read-only) The height of the risers. If Data**Riser Height Enforce** is 0 it is calculated (Data**Height** / Data**Number of Steps**). Else it is the same as Data**Riser Height Enforce**.
- Data**Riser Height Enforce** (`Length`): The enforced height of the risers.
- Data**Riser Thickness** (`Length`): The thickness of the risers.
- Data**Tread Depth** (`Length`): (read-only) The depth of the treads. If Data**Tread Depth Enforce** is 0 it is calculated (Data**Length** / Data**Number of Steps**). Else it is the same as Data**Tread Depth Enforce**.
- Data**Tread Depth Enforce** (`Length`): The enforced depth of the treads.
- Data**Tread Thickness** (`Length`): The thickness of the treads.

Structure

- Data**Connection Down Start Stairs** (`Enumeration`): The type of connection between the lower floor slab and the start of the stairs. Can be `HorizontalCut`, `VerticalCut` or `HorizontalVerticalCut`.
- Data**Connection End Stairs Up** (`Enumeration`): The type of connection between the end of the stairs and the upper floor slab. Can be `toFlightThickness` or `toSlabThickness`.
- Data**Down Slab Thickness** (`Length`): The thickness of the lower floor slab.
- Data**Flight** (`Enumeration`): The direction of the flight after the landing. Can be `Straight`, `HalfTurnLeft` or `HalfTurnRight`. The Data**Landings** property must be set to `At center`.
- Data**Landings** (`Enumeration`): The type of landings. Can be `None` or `At center` (`At each corner` not implemented yet).
- Data**Stringer Overlap** (`Length`): The overlap of the stringers above the bottom of the treads.
- Data**Stringer Width** (`Length`): The width of the stringers.
- Data**Structure** (`Enumeration`): The structure type of the stairs. Can be `None`, `Massive`, `One stringer` or `Two stringers`. For the last two options, the Data**Stringer Width** and Data**Tread Thickness** properties must have non-zero values.
- Data**Structure Offset** (`Length`): The offset between the border of the stairs and the structure.
- Data**Structure Thickness** (`Length`): The thickness of the structure.
- Data**Up Slab Thickness** (`Length`): The thickness of the upper floor slab.
- Data (Hidden)**Winders** (`Enumeration`): The type of winders. Not implemented.

## Limitations

- Straight, HalfTurnLeft or HalfTurnRight stairs and landings are available at the moment
- See the forum entry for circle stairs.
- See the forum announcement.

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Stairs tool can be used in macros and from the Python console by using the following function:

```
Stairs = makeStairs(baseobj=None, length=None, width=None, height=None, steps=None, name="Stairs")

```

- Creates a `Stairs` object from the given `baseobj`.
- If `baseobj` is not given, it will use `length`, `width`, `height`, and `steps`, to build a solid object.

Example:

```
import Arch

Stairs = Arch.makeStairs(length=5000, width=1200, height=3000, steps=14)

```

PipeConnector Roof BIM BIM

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
