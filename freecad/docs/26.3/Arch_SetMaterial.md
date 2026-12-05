# Arch SetMaterial
<!-- source: https://wiki.freecad.org/Arch_SetMaterial | version: 26.3 | category: User_Documentation -->

Arch THIS COMMAND IS OBSOLETE
 It is not available in 1.0 and above. Use BIM Material instead.

| Arch SetMaterial |
| Menu location |
|---|
| Arch → Material tools → Material |
| Workbenches |
|---|
| Arch, BIM |
| Default shortcut |
|---|
| MT |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Arch MultiMaterial |
|  |

## Description

This tool allows to add materials to the active document and attribute a material to an Arch object. A Material contains all the properties of a certain material and controls the color of the object it is attached to. Materials are stored in a **Materials** folder in the active document.

## Usage

1. Optionally, select one or more objects to which you wish to attribute a new material.
2. There are several ways to invoke the command:

  - Press the Material button in the toolbar.
  - Use the M then T keyboard shortcut.
  - Use the **Arch → Material Tools → Material** entry from the top menu.

3. Load a preset material, or create a new one by filling the fields.
4. Press OK.

## Options

- Upon creating a new material, a task panel allows you to set different options:

- **Choose preset**: Choose one of the preset materials, to be used as is, or to be adapted by modifying the fields below
- **Name**: Choose a name for the material
- **Edit button**: This opens the current material in FreeCAD's Material editor, which allows you to edit many additional properties and add your own custom ones
- **Description**: A more detailed description of the material
- **Color**: A display color for the material, which will be applied to all objects that use that material
- **Section Color**: A display color for the material, which will be applied on TechDraw pages, when an object with this material is cut, and the "Display materials" property of the containing section plane is set to True.
- **Code**: A name and reference number of a specification system such as Masterformat or Omniclass.
- **Code browser button**: Not implemented yet - will allow to open the reference in a web browser
- **URL**: An URL where more information about the material can be found
- **URL button**:Opens the URL in a web browser

## Relation to IFC

This roughly corresponds to IfcMaterial.

Arch BIM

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
