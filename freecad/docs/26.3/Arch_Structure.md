# Arch Structure
<!-- source: https://wiki.freecad.org/Arch_Structure | version: 26.3 | category: User_Documentation -->

Nest StructuralSystem BIM

| Arch Structure |
| Menu location |
|---|
| Utils → Structure Tools → Structure |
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
| Arch Wall, Arch Rebar |
|  |

## Description

The Arch Structure tool allows you to build structural elements such as columns or beams, by specifying their width, length and height, or by basing them on a 2D profile (face, wire or sketch).

If no profile is given, a set of presets are available to quickly build a structural element from a predefined standard profile.

Column based on a 2D base profile; a column and a beam defined by their height, length and width, without a base profile; a metallic structure based on a 2D face

## Usage

1. Select a 2D base object (profile, sketch, face or closed Draft object) (optional).
2. Select the **Utils → Structure Tools →  Structure** option from the menu.
3. Adjust the desired properties.

## Options

- When no 2D base object is selected, the structure tool has 2 drawing modes: Column and beam:

  - In column mode, you are asked to pick one point on screen or by entering coordinates. The new structural object will be placed at that point.
  - In beam mode, you are asked to pick two points on screen or by entering coordinates. The new structural object will span between these two points.

- The height, width and length of a structure can be adjusted after creation
- Press Esc or the Cancel button to abort the current command.
- Double-clicking a structure in the Tree View opens a task panel from which the common component properties: Data**Base**, Data**Additions** and Data**Subtractions**, can be edited. introduced in 26.3: Several specific structure properties can be edited as well.
- In the edit task panel, it is also possible to add axes systems to the structural element. When adding one axes system, the structural element will be copied once on each axis of the system. When adding two axes systems, the structural element will be copied once on each intersection of the two systems.

## Properties

An Arch Structure object shares the common properties and behaviors of all Arch Components.

### Data

Component

See Arch Component.

Extrusion Path

- Data**Base Mirror** (`Bool`): TBD
- Data**Base Offset X** (`Distance`): TBD
- Data**Base Offset Y** (`Distance`): TBD
- Data**Base Perpendiculat To Tool** (`Bool`): TBD
- Data**Rotation** (`Angle`): TBD
- Data**Computed Length** (`Length`): TBD
- Data**Tool** (`LinkSubList`): an optional extrusion path, which can be any type of wire. If this property is empty, the extrusion will be straight, and happen in the direction given by the Data**Normal** property
- Data**Tool Offset First** (`Distance`): TBD
- Data**Tool Offset Last** (`Distance`): TBD

IFC

See Arch Component.

IFC Attributes

See Arch Component.

Structure

- Data**Face Maker** (`Enum`): specifies the type of face generation algorithm to use to build the profile. The options are:

  - `None`
  - `Simple`: makes faces from all closed wires, ignoring overlaps.
  - `Cheese`: makes faces with holes, but no faces within holes.
  - `Bullseye`: makes faces with holes, including islands within holes.

- Data**Height** (`Length`): specifies the height of the structure, or the extrusion length when based on a profile. If no height is given, and the structure is inside an Arch Level object with its height defined, the structure will automatically take the value of the floor height.
- Data**Length** (`Length`): specifies the length of the structure. This is only used if the structure is not based on a profile.
- Data**Nodes** (`VectorList`): TBD.
- Data**Nodes Offset** (`Distance`): specifies an optional offset between the centerline and the nodes line.
- Data**Normal** (`Vector`): specifies the direction in which the base face of this structure will be extruded. If this property is kept to (0,0,0), the direction will be automatically set to the normal direction of the base face.
- Data**Profile** (`String`): TBD.
- Data**Width** (`Length`): specifies the width of the structure. This is only used if the structure is not based on a profile.

### View

- View**Nodes Type**: The type of structural nodes of this object, linear or area.
- View**Show Nodes**: Shows or hides the structural nodes.

## Presets

The Structure tool also features a series of presets that allow to quickly build standard metallic profiles or precast concrete elements.

Some presets for steel structures

The presets are obtained by choosing a **Category** from the structure options panel. Available categories are **Precast concrete** or any of the industry-standard metallic profiles such as **HEA**, **HEB** or **INP**. For each of these categories, a number of presets are available. Once a preset is chosen, its individual parameters such as **Length**, **Width** or **Height** can be adjusted. However, for metallic profiles, the profile size is set by the preset and cannot be changed.

- The **Switch Length/Height** button can be used to switch Length and Height values, and therefore building a horizontal beam rather than a vertical column.
- The **Switch Length/Width** button can be used to switch Length and Width values.

Some presets for precast concrete structures

## Structural nodes

Structural objects also have the ability to display structural nodes. Structural nodes are a sequence of 3D points stored in a Data**Nodes** (`VectorList`) property. By switching the View**Show Nodes** view property on/off, one can see the structural nodes of a structural element:

Structural nodes made visible for a set of structures

- Nodes are calculated and updated automatically, as long as you don't modify them manually. If you did, they won't be updated if the shape of the structural object changes, unless you use the "Reset nodes" tool below.
- Arch structures can have not only linear nodes, but also planar nodes. For this:

  1. There must be at least 3 vectors in the "Nodes" property of the object.
  2. The View**Nodes Type** property of their ViewObject must be set to "Area".

- When the nodes calculation is automatic (that is, if you never touched them manually), when setting the "Role" property of a structure to "Slab", it will automatically become a planar node (there will be more than 3 vectors and the View**Nodes Type** property will be set to "Area").
- When editing a structure object (double-click), a couple of node tools are available in the task panel:

  - Reset the nodes to automatic calculation, in case you modified them manually
  - Edit the nodes graphically, works the same way as Draft Edit
  - Extend the nodes of the edited object until it touches the node of another object
  - Make the node of this object and another one coincident
  - Toggle the display of all nodes of all structural objects of the document on/off

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Structure tool can be used in macros and from the Python console by using the following function:

```
structure = makeStructure(baseobj=None, height=None)
structure = makeStructure(baseobj=None, length=None, width=None, height=None, name="Structure")

```

- Creates a `structure` object from the given `baseobj`, which is a closed profile, and the given extrusion `height`.

  - If no `baseobj` is given, you can provide the numerical values for the `length`, `width`, and `height` to create a block structure.
  - The `baseobj` can also be any existing solid object.

Example:

```
import FreeCAD
import Draft
import Arch

rect = Draft.make_rectangle(200, 300)
structure1 = Arch.makeStructure(rect, height=2000)
FreeCAD.ActiveDocument.recompute()

structure2 = Arch.makeStructure(None, length=500, width=1000, height=3000)
Draft.move(structure2, FreeCAD.Vector(2000, 0, 0))
FreeCAD.ActiveDocument.recompute()

```

Nest StructuralSystem BIM BIM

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
