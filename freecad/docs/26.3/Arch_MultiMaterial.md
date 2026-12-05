# Arch MultiMaterial
<!-- source: https://wiki.freecad.org/Arch_MultiMaterial | version: 26.3 | category: User_Documentation -->

Arch THIS COMMAND IS OBSOLETE
 It is not available in 1.0 and above. Use BIM Material instead.

| Arch MultiMaterial |
| Menu location |
|---|
| Arch → Material tools → Multi-Material |
| Workbenches |
|---|
| Arch, BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| Arch SetMaterial |
|  |

## Description

The Multi-Material tool defines a list of materials with, for each material, a name and a thickness value. This multi-materials list can then be added to an Arch object instead of a single Arch Material .

Not all Arch objects can currently make use of multi-materials, and the way they use them differs. Currently:

- Walls with a MultiMaterial will use the material definitions and thicknesses to create a multi-layer wall.
- Windows with a MultiMaterial will attribute materials with a given name defined inside the MultiMaterial to window components with the same name or type (see below). Material thickness is not considered.
- Curtain Walls with a MultiMaterial will attribute materials with a given name defined inside the MultiMaterial to curtain wall components with the same name or type (see below). Material thickness is not considered.
- Panels with a MultiMaterial will use the material definitions and thicknesses to create a multi-layer panel.

## Usage

1. Create first a series of Arch Materials that you will need in your Multi-Material.
2. Optionally, select an Arch object you wish to attribute the new Multi-Material to.
3. Press the Multi-Material button.
4. Set the desired material layers.

## Options

Upon creating or editing a multi-material by double-clicking it in the tree, the following options are available:

- **Duplicate** another existing Multi-Material from the same document. This only copies the values over, and doesn't link the two multi-materials in any way.
- The **Name** field will also set the material object's Label
- The **Composition** list is the list of the different material layers that compose this multi-material. Each layer has a name, a material and a thickness value.
- Click Add to add a new layer, Up to move a selected layer up, Down to move a selected layer down, or Del to delete a selected layer.
- The **Name** of a layer will offer you a drop-down list of available default window components, the **Material** will offer you a drop-down list of available Arch Materials in the same document, and **Thickness** can be set to any value in any unit
- The **Name** of a layer defines the components of a window or curtain wall, to which this layer will be assigned. It is mandatory
- The **Material** field is mandatory.
- The **Thickness** field can be left blank (it will then adopt a value of 0). It sets the thickness of the layer when used for walls and panels.
- If a multi-material contains layers with a thickness of zero, that thickness is considered variable. BIM objects that use the multi-material, such as Walls and Panels, will treat that accordingly, and give that layer the remaining space available given their own width or thickness.
- If a multi-material contains a layer with a negative thickness, that layer is considered empty. This can be used, for example, to represent air gaps.
- If you name the different components of a multi-material "Frame", "Solid panel", "Glass panel" or "Louvre", and apply that material to a window, the given materials will be applied to the corresponding window components.

## Relation to IFC

This roughly corresponds to a combination of IfcMaterialLayerSet and IfcMaterialLayer.

## Limitations

## Scripting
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
