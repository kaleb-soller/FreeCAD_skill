# Arch Component
<!-- source: https://wiki.freecad.org/Arch_Component | version: 26.3 | category: User_Documentation -->

Library Reference BIM

| Arch Component |
| Menu location |
|---|
| 3D/BIM → Generic 3D Tools → Component‏ |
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

The Arch Component tool creates a non-parametric component from any Part-based object. This gives the Part-based object the same attributes and properties as other Arch objects, and allows to specify how it should be exported to IFC by setting its Data**Ifc Type** property.

## Usage

1. Select a Part-based object.
2. There are several ways to invoke the command:

  - Press the Component button.
  - Select the **3D/BIM → Generic 3D Tools →  Component** option from the menu.

## Properties

The Arch Component object is also a base shared by all other Arch objects (Arch Wall, Arch Structure, etc.). Therefore some of its properties and behaviours are common to all Arch objects (except tools that don't produce solid objects, like Arch Section Plane or Arch Axis).

### Data

Component

- Data**Additions** (`LinkList`): Arch Components have an addition property, that can hold reference to any number of other Shape-based objects. The shape of these additions will be united with the base shape of the component, to produce the final shape. See Notes.

- Data**Axis** (`Link`): An optional axis or axis system on which this object should be duplicated.

- Data**Base** (`Link`): Arch Components are always based on a Shape-based base object. Some types of Arch objects will just use the Base shape as is, others (for example Arch Wall) will do some additional operations on it, such as an extrusion. For some types, having a base object is not mandatory (Arch Structure).

- Data**Clone Of** (`Link`): Any Arch Component can be a clone of another Arch Component of the same type (a Wall can only be a clone of another Wall, etc.). The only exception is the generic Arch Component (as produced by this command), that can be clone of any other type (Wall, structure, window, etc.). This allows to use a generic Arch Component to override the type of another one.

- Data**Hi Res** (`Link`): Arch Components can use the shape of another object as a higher-resolution version of themselves. For this, both the Hi Res property and the Hi Res display mode must be set. This allows, for example, to make a simple wall, and then model every brick that composes the wall, for example with Part Box. Then, use a compound of those bricks as a high-resolution version of the wall. The shape of the wall is not modified by adding a Hi-Res object. Only its representation in the 3D View will change by adopting the representation of the high-resolution version instead of its own.

- Data**Horizontal Area** (`Area`): The area of the projection of this object onto the XY-plane (read-only).

- Data**Material** (`Link`): All Arch Components have a Material slot, that can contain either a Material or a MultiMaterial (not all Arch object type support the use of MultiMaterials). The DiffuseColor and Transparency properties of the attached material will define the Shape color and transparency of the Arch component. The material will be imported and exported to IFC, OBJ and DAE.

- Data**Move Base** (`Bool`): Specifies if moving this object moves its base instead.

- Data**Move With Host** (`Bool`): When a component is embedded inside another (for example a window inside a wall), setting this property to True will make the object move and rotate together when its host object is moved or rotated using Draft Move or Draft Rotate.

- Data**Perimeter Length** (`Length`): The perimeter length of the horizontal area (read-only).

- Data**Standard Code** (`String`): An optional standard (OmniClass, etc.) code for this component.

- Data**Subtractions** (`LinkList`): Arch Components have an subtraction property, that can hold reference to any number of other Shape-based objects. The shape of these objects will be subtracted from the base shape of the component, to produce the final shape. See Notes.

- Data**Vertical Area** (`Area`): The area of all vertical faces of this object (read-only).

IFC

- Data (Hidden)**Ifc Data** (`Map`):

- Data (Hidden)**Ifc Properties** (`Map`):

- Data**Ifc Type** (`Enumeration`): Each Arch Component, besides the function defined by its type (wall, window, etc.), also has a Role property, that can define further which kind of function it performs. For example, an Arch Structure can have a beam or column role. Generic Arch Components (as produced by this command) can have any role available in the whole Arch workbench. The role is what is used to define the type of IFC object to export to when exporting to IFC.

IFC Attributes

- Data**Description** (`String`): All Arch Components have a Description field, that can contain any text. This is used when exporting to IFC.

- Data**Global Id** (`String`):

- Data**Object Type** (`String`):

- Data**Predefined Type** (`Enumeration`):

- Data**Tag** (`Enumeration`): The Tag property is another text field, which can be used to give an additional custom identity to objects.

## Notes

- The Placement of the Arch Component is applied after the additions and subtractions are done, so these are performed against the base object at its base location. Then the result is moved to the location of the Placement.

- Objects can be added or removed to/from a Component's Additions and Subtractions lists by selecting both the object and the component, and using the Arch Add or Arch Remove commands, or from the task panel by double-clicking the Component in the Tree View. The task panel also allows to check which object is currently part of these lists.

Library Reference BIM BIM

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
