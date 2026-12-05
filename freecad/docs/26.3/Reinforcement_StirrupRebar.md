# Reinforcement StirrupRebar
<!-- source: https://wiki.freecad.org/Reinforcement_StirrupRebar | version: 26.3 | category: User_Documentation -->

LShapeRebar BentShapeRebar Reinforcement

| Reinforcement StirrupRebar |
| Menu location |
|---|
| 3D/BIM → Reinforcement Tools → Stirrup |
| Workbenches |
|---|
| Reinforcement, BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| *None* |
|  |

## Description

The Reinforcement StirrupRebar tool allows the user to create a set of stirrup reinforcing bars inside an Arch Structure object.

This tool is part of the Reinforcement Workbench, an external workbench that can be installed with the Addon Manager.

One set of stirrup reinforcement bars inside an Arch Structure object

## Usage

1. Select any face of a previously created Structure object.
2. Then select Stirrup from the rebar tools.
3. A task panel will pop-out on the left side of the screen as shown below.
4. Select the desired orientation.
5. Populate the inputs like 'Left Cover', 'Right Cover', 'Top Cover', 'Bottom Cover', 'Front Cover', 'Bent Angle', 'Bent Factor', 'Rounding' and 'Diameter' of the rebar.
6. Select the mode of distribution either 'Amount' or 'Spacing'.

  - If 'Spacing' is selected, a user can also opt for custom spacing.

7. Pick Selected Face is used to verify or change the face for rebar distribution.
8. Click OK or Apply to generate the rebars.
9. Click Cancel to exit the task panel.

Task panel for the tool

## Properties

- Data**Front Cover**: The distance between rebar and selected face.
- Data**Right Cover**: The distance between the right end of the rebar to right face of the structure.
- Data**Left Cover**: The distance between the left end of the rebar to the left face of the structure.
- Data**Bottom Cover**: The distance between rebar from the bottom face of the structure.
- Data**Top Cover**: The distance between rebar from the top face of the structure.
- Data**Bent Angle**: Bent angle defines the angle at the ends of a stirrup.
- Data**Bent Factor**: Bent Factor defines length of stirrup end.
- Data**Amount**: The amount of rebars.
- Data**Spacing**: The distance between the axes of each bar.

## Scripting

See also: Arch API, Reinforcement API and FreeCAD Scripting Basics.

The Reinforcement StirrupRebar tool can be used in macros and from the Python console by using the following function:

```
Rebar = makeStirrup(l_cover, r_cover, t_cover, b_cover, f_cover,
                    bentAngle, bentFactor, diameter, rounding, amount_spacing_check, amount_spacing_value,
                    structure=None, facename=None)

```

- Creates a `Rebar` object from the given `structure`, which is an Arch Structure, and `facename`, which is a face of that structure.

  - If no `structure` nor `facename` are given, it will take the user selected face as input.

- `l_cover`, `r_cover`, `t_cover`, `b_cover`, and `f_cover` are inner offset distances for the rebar elements with respect to the faces of the structure. They are respectively the left, right, top, bottom, and front offsets.
- `diameter` is the diameter of the reinforcement bars inside the structure.
- `rounding` is the parameter that determines the bending radius of the reinforcement bars as they make a loop.
- `bentLength` and `bentAngle` define the length and angle of the tip of the reinforcement loop.
- `amount_spacing_check` if it is `True` it will create as many reinforcement loops as given by `amount_spacing_value`; if it is `False` it will create reinforcement loops separated by the numerical value of `amount_spacing_value`.
- `amount_spacing_value` specifies the number of reinforcement loops, or the value of the separation between them, depending on `amount_spacing_check`.

### Create

```
import Draft, Arch, Stirrup

# It doesn't work if the structure is not based on a face
# Structure = Arch.makeStructure(length=1000, width=400, height=400)

Rect = Draft.makeRectangle(400, 400)
Structure = Arch.makeStructure(Rect, height=1600)
Structure.ViewObject.Transparency = 80
FreeCAD.ActiveDocument.recompute()

Rebar = Stirrup.makeStirrup(20, 20, 20, 20, 20,
                            115, 4, 8, 2, True, 10, Structure, "Face6")

```

### Edit

You can change the properties of the rebar with the following function:

```
editStirrup(Rebar, l_cover, r_cover, t_cover, b_cover, f_cover,
            bentAngle, bentFactor, diameter, rounding, amount_spacing_check, amount_spacing_value,
            structure=None, facename=None)

```

- `Rebar` is a previously created `StirrupRebar` object.
- The other parameters are the same as required by the `makeStirrup()` function.
- `structure` and `facename` may be omitted so that the rebar stays in the original structure.

```
import Stirrup

Stirrup.editStirrup(Rebar, 20, 20, 20, 20, 50,
                    100, 4, 14, 8, True, 8)

```

LShapeRebar BentShapeRebar Reinforcement BIM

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
