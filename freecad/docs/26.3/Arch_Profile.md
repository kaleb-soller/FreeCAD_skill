# Arch Profile
<!-- source: https://wiki.freecad.org/Arch_Profile | version: 26.3 | category: User_Documentation -->

FootingRebars Box BIM

| Arch Profile |
| Menu location |
|---|
| 3D/BIM → Generic 3D Tools → Profile |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| *None* |
|  |

## Description

The **Arch Profile** tool builds a parametric 2D profile object. This object can then be used as a base in different other tools that perform extrusions, such as Arch Frame, Arch CurtainWall or Part Extrude.

See the list of available presets.

The profile tool is also integrated to the Arch Structure tool, all preset profiles are also available there.

## Usage

1. Press the Profile button
2. Select a preset in the tool task panel
3. Click a point in the 3D View to place the profile

## Properties

### Data

- Data**Height**: The overall height of the profile
- Data**Width**: The overall width of the profile
- Data**Diameter**: The diameter of the profile (circular profiles only)
- Data**Thickness**: The thickness of the tube wall (circular and rectangular hollow profiles only)
- Data**Web Thickness**: The thickness of the profile web (H and I profiles only)
- Data**Flange Thickness**: The thickness of the profile flange (H and I profiles only)

## Adding custom profiles

An additional CSV file can be created by the user, containing custom profile definitions. It must be named `profiles.csv`, and placed in

```
$FREECAD_USER_DIR/BIM/

```

The `$FREECAD_USER_DIR` can be obtained from the Python Console:

```
FreeCAD.getUserAppDataDir()

```

The contents of your custom `profiles.csv` file must be modeled upon the same rules as the profiles.csv in the source code.

The CSV file must contain one line per available profile, formatted as follows:

- For C profiles: Category, Name, Profile class, Diameter, Thickness
- For H, U and T profiles: Category, Name, Profile class, Width, Height, Web thickness, Flange thickness
- For L profiles: Category, Name, Profile class, Width, Height, Thickness
- For R profiles: Category, Name, Profile class, Width, Height
- For RH profiles: Category, Name, Profile class, Width, Height, Thickness

All measurements must be in millimeters. Possible profile classes are:

- C: Circular tube
- H: H or I profile
- R: Rectangular
- RH: Rectangular hollow
- U: U profile
- L: L profile
- T: T profile

Additional profile types can be created, but a corresponding class must first be defined in ArchProfile.py.

## Scripting

The Profile tool can be used in macros and from the Python console by using the following function:

```
profile = makeProfile(profile_list)

```

Where `profile_list` contains the different elements of a list in the CSV file.

Example:

```
import Arch
Arch.makeProfile([0, 'REC', 'REC100x100', 'R', 100, 100])

```

Where the first element of the list is an order number that is not used yet.

FootingRebars Box BIM BIM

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
