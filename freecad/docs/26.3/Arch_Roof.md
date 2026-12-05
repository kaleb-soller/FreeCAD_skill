# Arch Roof
<!-- source: https://wiki.freecad.org/Arch_Roof | version: 26.3 | category: User_Documentation -->

Stairs Frame BIM

| Arch Roof |
| Menu location |
|---|
| 3D/BIM → Roof |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| RF |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Arch Roof** tool allows for the creation of a sloped roof from a selected wire. The created roof object is parametric, keeping its relationship with the base object. The principle is that each edge is seen allotting a profile of roof (slope, width, overhang, thickness).

**Note:** This tool is still in development, and might fail with very complex shapes.

View from above a building model showing the roof with certain transparency

## Usage (wire base)

1. Create a closed wire with following the counter-clockwise direction and select it.
:
2. Press the Roof button, or press R then F keys
3. The default roof object could have a strange shape, it's because the tool is missing some necessary information.
4. After creating the default roof, double click on the object in the Tree View to access and edit all the properties. Angle must be between 0 and 90.
:
5. Each line corresponds to a roof pane. So you can set the properties you want for each roof pane.
6. To help you, you can set `Angle` or `Run` to `0` and define a `Relative Id`, this makes an automatic calculation to find the data relative to the `Relative Id`.
7. It works like this:

  1. If `Angle = 0` and `Run = 0` then profile is identical to the relative profile.
  2. If `Angle = 0` then `Angle` is calculated so that the height is the same one as the relative profile.
  3. If `Run = 0` then `Run` is calculated so that the height is the same one as the relative profile.

8. Finally, set an Angle to 90° to make a gable.
:
9. *Note*: for better comprehension, please see this youtube clip.

## Usage (solid base)

If your roof has a complex shape (e.g. contains pitched windows or other non-standard features) you can create a custom solid object using various other FreeCAD workbenches (Part, Sketcher etc.). And then use this solid as the Data**Base** object of your roof:

1. Select the solid base object.
2. Press the Arch Roof button, or press R then F keys.

## Subtracting a roof

Roofs have an automatically generated subtraction volume (introduced in 1.0 for roofs with a solid base). When a roof is removed from the walls of a building, both the roof itself as well as everything above it is subtracted from the walls.

introduced in 1.0: It is possible to override the automatic subtraction volume by setting the Data**Subvolume** property of the roof to a custom solid object.

Solid-based roof before (1st image) and after (2nd image) removing it from walls.
 The 3rd image shows the automatically generated subtraction volume.

## Properties

An Arch Roof object shares the common properties and behaviors of all Arch Components.

### Data

Roof

- Data**Angles** (`FloatList`): The list of angles of the roof segments.
- Data**Border Length** (`Length`): The total length of the borders of the roof.
- Data**Face** (`Integer`): The face number of the base object used to build the roof (not used).
- Data**Flip** (`Bool`): Specifies if the direction of the roof should be flipped.
- Data**Heights** (`FloatList`): The list of calculated heights of the roof segments.
- Data**Id Rel** (`IntegerList`): The list of IDs of the relative profiles of the roof segments.
- Data**Overhang** (`FloatList`): The list of overhangs of the roof segments.
- Data**Ridge Length** (`Length`): The total length of the ridges and hips of the roof.
- Data**Runs** (`FloatList`): The list of horizontal length projections of the roof segments.
- Data**Subvolume** (`Link`): The volume to subtract. If specified it is used instead of the auto-generated subvolume. introduced in 1.0
- Data**Thickness** (`FloatList`): The list of thicknesses of the roof segments.

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Roof tool can be used in macros and from the Python console by using the following function:

```
Roof = makeRoof(baseobj=None, facenr=0, angles=[45.,], run=[], idrel=[0,], thickness=[50.,], overhang=[100.,], name="Roof")

```

- Creates a `Roof` object from the given `baseobj`, which can be a closed wire or a solid object.

  - If `baseobj` is a wire, you can provide lists for `angles`, `run`, `idrel`, `thickness`, and `overhang`, for each edge in the wire to define the shape of the roof.
  - The lists are automatically completed to match the number of edges in the wire.

Example:

```
import FreeCAD as App
import Arch, Draft

doc = App.newDocument()

rect = Draft.makeRectangle(3000, 4000)
doc.recompute()

roof = Arch.makeRoof(rect, angles=[30.,])

p1 = App.Vector(0, 0, 0)
p2 = App.Vector(1000, 1000, 0)
p3 = App.Vector(0, 2000, 0)

wire = Draft.make_wire([p1, p2, p3], closed=True)
doc.recompute()

roof1 = Arch.makeRoof(wire)

doc.recompute()

```

Stairs Frame BIM BIM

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
