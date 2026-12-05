# Arch CurtainWall
<!-- source: https://wiki.freecad.org/Arch_CurtainWall | version: 26.3 | category: User_Documentation -->

Wall Column BIM

| Arch CurtainWall |
| Menu location |
|---|
| 3D/BIM → Curtain Wall |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| CW |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| *None* |
|  |

## Description

The **Arch CurtainWall** tool creates a curtain wall by subdividing a base face into quadrangular faces, then creating vertical mullion on the vertical edges, horizontal mullions on the horizontal edges, and filling the spaces between mullions with panels.

Curtain Walls can be created from any type of existing object, in which case all the faces of the object will be subdivided. It works therefore best if used with an object that has only one face. Typically, you would first create a face, preferably bound by exactly 4 edges, that represents the area you want to fill with a curtain wall, then apply the tool.

Curtain walls can also be built from a linear object, such as a line, arc or polyline, like the normal wall tool.

Faces that have double curvature, or faces with more than 4 edges will work too, but the result is less predictable.

Faces will be divided in quadrangular facets. If the 4 points of the facet are coplanar, a square facet is created. If not, it is divided into two triangles and a diagonal mullion is added.

In case you need a non-regular subdivision, it is also possible to build your own subdivided object, for example using Arch Grid, and set the vertical and horizontal subdivisions of the curtain wall to 1.

You can also use the curtain wall tool without any selected object, in which case you will be able to draw a baseline, which will the be extruded vertically to form the face on which the curtain wall will be built.

## Usage

### Drawing a curtain wall from scratch

1. Make sure nothing is selected
2. There are several ways to invoke the tool:

  - Press the Curtain Wall button.
  - Select the **3D/BIM →  Curtain Wall** option from the menu.
  - Use the keyboard shortcut: C then W.

3. Click a first point on the 3D View, or type coordinates.
4. Click a second point on the 3D View, or type coordinates.
5. Adjust needed properties.

### Creating a curtain wall from a selected object

1. Select one or more base geometry objects (Draft object, sketch, etc).
2. Invoke the tool as described above.
3. Adjust needed properties.

## Options

- Double-clicking a curtain wall in the Tree View opens a task panel from which the common component properties: Data**Base**, Data**Additions** and Data**Subtractions**, can be edited. introduced in 26.3: Several specific curtain wall properties can be edited as well.
- Curtain wall mullions can be made from an automatic square profile (set their **Mullion Size** properties) or from a custom profile (set their **Mullion Profile** property). The mullions can be centered over each edge, or placed relatively to the (0,0,0) point by turning off the **Center Profile** property. For example, if you want a profile to be placed slightly behind the panels, you would draw that profile slightly below the (0,0,0) origin point.
- Curtain walls support Multi-materials. Inside the multi-material, the **Frame** layer will be used for the mullions, and the **Glass panel** layer for panels, or **Solid panel** if no Glass panel layer exists in the multi-material.
- Curtain walls can be based on a linear object such as a line, arc or polyline. In that case, internally, a base surface will be built by extruding the linear object along the direction given by the **Vertical Direction** property, by the length given by the **Height** property.

## Properties

An Arch CurtainWall object shares the common properties and behaviors of all Arch Components.

- Data**Vertical Mullion Number**: The number of vertical mullions
- Data**Vertical Mullion Alignment**: If the profile of the vertical mullions get aligned with the surface or not
- Data**Vertical Sections**: The number of vertical sections of this curtain wall
- Data**Vertical Mullion Height**: The height of the vertical mullions profile, if no profile is used
- Data**Vertical Mullion Width**: The width of the vertical mullions profile, if no profile is used
- Data**Vertical Mullion Profile**: A profile for vertical mullions (disables vertical mullion size)
- Data**Horizontal Mullion Number**: The number of horizontal mullions
- Data**Horizontal Mullion Alignment**: If the profile of the horizontal mullions gets aligned with the surface or not
- Data**Horizontal Sections**: The number of horizontal sections of this curtain wall
- Data**Horizontal Mullion Height**: The height of the horizontal mullions profile, if no profile is used
- Data**Horizontal Mullion Width**: The width of the horizontal mullions profile, if no profile is used
- Data**Horizontal Mullion Profile**: A profile for horizontal mullions (disables horizontal mullion size)
- Data**Diagonal Mullion Number**: The number of diagonal mullions
- Data**Diagonal Mullion Size**: The size of the diagonal mullions, if any, if no profile is used
- Data**Diagonal Mullion Profile**: A profile for diagonal mullions, if any (disables horizontal mullion size)
- Data**Override Edges**: (introduced in 1.0) Input are index numbers of edges of Base ArchSketch/Sketch geometries (in Edit mode). Selected edges are used to create the shape of this Arch Curtain Wall (instead of using all edges by default). Ignored if Base ArchSketch provided the selected edges. ENHANCEMENT by ArchSketch: GUI 'Edit Curtain Wall' Tool is provided in the external SketchArch Add-on to let users to select the edges interactively. 'Toponaming-Tolerant' if ArchSketch is used in Base (and SketchArch Add-on is installed). Warning: Not 'Toponaming-Tolerant' if just Sketch is used. (See forum thread - https://forum.freecad.org/viewtopic.php?t=73018&start=40#p756554)
- Data**Panel Number**: The number of panels
- Data**Panel Thickness**: The thickness of the panels
- Data**Swap Horizontal Vertical**: Swaps horizontal and vertical lines
- Data**Refine**: Perform subtractions between components so none overlap
- Data**Center Profiles**: Centers the profile over the edges or not
- Data**Vertical Direction**: The vertical direction reference to be used by this object to deduce vertical/horizontal directions. Keep it close to the actual vertical direction of your curtain wall
- Data**Height**: The height of this curtain wall, in case it is based on a linear object
- Data**Host**: The host of this curtain wall. The curtain wall will appear embedded in its host object in the Tree View (no other action is performed)

## Making frame walls

Curtain walls are convenient to use in conjunction with walls to create frame walls (walls where an inner, structural layer is made of frames, usually wooden or metal, instead of an homogeneous material such as concrete or brick).

The procedure described below creates a wall and a curtain wall based on a same baseline, then gives the wall a multi-material which leaves an empty space, where the curtain wall is placed:

1. Create a normal Wall, either by clicking two points of from an existing linear object
2. Select the base object of the newly created wall
3. Press the Curtain Wall button, or press the C then W keys to create a curtain wall from the same baseline as the wall
4. Make sure both the wall and curtain wall have the same **Height**
5. Set the number of **horizontal sections** of the curtain wall to zero if you wish only vertical frames
6. Set the desired **horizontal mullion width** and **horizontal mullion height** (or use a mullion profile)
7. Prepare two (or more) materials, one for the panels, one for the void where the frame will be
8. Make one multi-material, using one layer of the panel material, one layer of the void material with a negative width value (which will make it not drawn) corresponding to the vertical mullion height of the curtain wall, and another layer of panel material
9. Attribute the multi-material to the wall
10. Set the **Host** property of the curtain wall to the wall we created in first point

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Curtain wall tool can be used in macros and from the Python console by using the following function:

```
MyCurtainWall = makeCurtainWall(baseobj)

```

Example:

```
import FreeCAD, Draft, Arch

p1 = FreeCAD.Vector(0, 0, 0)
p2 = FreeCAD.Vector(2000, 0, 0)
baseline = Draft.makeLine(p1, p2)
baseface = FreeCAD.ActiveDocument.addObject('Part::Extrusion','Extrusion')
baseface.Base = baseline
baseface.DirMode = "Normal"
baseface.LengthFwd = 2000
curtainwall = Arch.makeCurtainWall(baseface)
curtainwall.VerticalSections = 6
FreeCAD.ActiveDocument.recompute()

```

Wall Column BIM BIM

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
