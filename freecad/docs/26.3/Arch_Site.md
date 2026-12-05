# Arch Site
<!-- source: https://wiki.freecad.org/Arch_Site | version: 26.3 | category: User_Documentation -->

Sketch Building BIM

| Arch Site |
| Menu location |
|---|
| 3D/BIM → Site |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| SI |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Arch Site** is a special object that combines properties of a standard FreeCAD group object and Arch objects. It is particularly suited for representing a whole project site, or terrain. In IFC-based architectural work, it is mostly used to organize your model, by containing building objects. The site is also used to manage and display a physical terrain, and can compute volumes of earth to be added or removed.

## Usage

1. Optionally, select one or more objects to be included in your new site.
2. Press the Site button, or press the S then I keys.

## Options

- After creating a site, you can add objects to it by drag and dropping them in the Tree View or by using the Add Component tool. This only determines which objects are part of the given site, and has no effect on the terrain.
- You can remove objects from a site by drag and dropping them out of it in the Tree View or by using the Remove Component tool.
- You can add a terrain object by editing the Site's Data**Terrain** property. The terrain can be an open shell or a solid.
- Double-clicking a site in the Tree View opens a task panel from which its Data**Additions** (must be solids) and Data**Subtractions** (idem) and Data**Group** properties can be edited. introduced in 26.3: Several additional properties can be edited as well.
- The Data**Extrusion Vector** property can be used to solve some problems that can appear when the terrain is an open shell and there are additions and/or subtractions. In order to perform those additions/subtractions, the open shell is extruded into a solid, which is then appropriately unioned/subtracted. Depending on the terrain topology, this extrusion might fail with the default extrusion vector. You might then be able to remedy the problem by changing this to a different value. This property is ignored if the terrain is a solid.

## Properties

### Data

Site

- Data**Addition Volume** (`Volume`): The volume of earth to be added to this terrain.
- Data**Additions** (`LinkList`): Other shapes that are appended to this object.
- Data**Address** (`String`): The street and house number of this site.
- Data**City** (`String`): The city of this site.
- Data**Country** (`String`): The country of this site.
- Data**Declination** (`Angle`): The angle between the true North and the North direction in this document, that is, the Y-axis. This means that by default North points to the Y-axis, and East to the X-axis; the angle increments counterclockwise. This property was previously known as Data**North Deviation**.
- Data**EPW File** (`FileIncluded`): Allow to attach an EPW file from the Ladybug EPW data website to this site. This is needed to display wind rose diagrams.
- Data**Elevation** (`Length`): The elevation of level 0 of this site.
- Data**Extrusion Vector** (`Vector`): An extrusion vector to use when performing boolean operations.
- Data**Latitude** (`Float`): The latitude of this site.
- Data**Longitude** (`Float`): The longitude of this site.
- Data**Origin Offset** (`Vector`): An optional offset between the model (0,0,0) origin and the point indicated by the geo-coordinates.
- Data**Perimeter** (`Length`): The perimeter length of the projected area.
- Data**Postal Code** (`String`): The postal or zip code of this site.
- Data**Projected Area** (`Area`): The area of the projection of this object onto the XY-plane
- Data**Region** (`String`): The region, province or county of this site.
- Data**Remove Splitter** (`Bool`): Remove splitters from the resulting shape.
- Data**Subtraction Volume** (`Volume`): The volume of earth to be removed from this terrain.
- Data**Subtractions** (`LinkList`): Other shapes that are subtracted from this object.
- Data**Terrain** (`Link`): The base terrain of this site
- Data**Time Zone** (`Integer`): Represents the time zone of the site's location. Since this value is an integer only standard time zones are allowed. If the View**Solar Diagram** property is set to `true`, and the right module is installed, this value will be used to generate more accurate solar and wind diagrams. The time zone should be an offset between -12 and +14, where 0 is at Greenwich, UK, (GMT+0). Positive values are to the East of Greenwich and negative values are to the West.
- Data**Url** (`String`): An url that shows this site in a mapping website.

### View

Compass

- View**Compass** (`Bool`): Default is `False`. Shows or hides the compass.
- View**Compass Position** (`Vector`): The position of the compass relative to the site placement.
- View**Compass Rotation** (`Angle`): The rotation of the compass relative to the site.
- View**Update Declination** (`Bool`): Default is `False`. Update the declination value based on the compass rotation.

Site

- View**Orientation** (`Enumeration`): Default is `Project North`. When set to `True North` the whole geometry will be rotated to match the true north of this site.
- View**Solar Diagram** (`Bool`): Default is `False`. Shows or hides the sun path diagram. See Solar and wind diagrams.
- View**Solar Diagram Color** (`Color`): The color of the sun path diagram.
- View**Solar Diagram Position** (`Vector`): The position of the sun path diagram.
- View**Solar Diagram Scale** (`Float`): The scale of the sun path diagram.
- View**Wind Rose** (`Bool`): Default is `False`. Shows or hides the wind rose diagram (requires the **EPW File** data property filled, and the Ladybug Python module installed. See Solar and wind diagrams).

## Typical workflow

Start by creating an object that represents your terrain. For example, it is easy to import mesh data, that can be turned into a Part Shape from menu **Part → Shape From Mesh**. Then, create a Site object, and set its Data**Terrain** property to the Part we just created:

Create some volumes (they must be solids) that represent the areas that you wish to be excavated or filled. Double-click the Site object in the Tree View, and add these volumes to the Additions or Subtractions groups. Click OK.

The site geometry will be recomputed and the areas, perimeter, and volumes properties recalculated.

## Solar and wind diagrams

If Ladybug is installed on your system, Arch Sites can display a sun path diagram and/or a wind rose. For this, Data**Longitude**, Data**Latitude** and Data**Declination** (previously Data**North Deviation**) must be correctly set, and View**Solar Diagram** or View**Wind Rose** set to `true`.

### Notes

- The diagram can be scaled, oriented and centered on a specific point in the model. It can also be turned on and off. At this point it is a visual rather than functional feature, and provided for display purposes only.
- If you don't have Ladybug, pysolar (version 0.7 and above) is still supported to generate sun path diagrams, but not wind roses. However, Ladybug is a much more powerful tool that will probably be used more in the future, so we recommend using it instead of pysolar. Ladybug can be installed simply via the pip Python package manager.

## Scripting

See also: Arch API and FreeCAD Scripting Basics.

The Site tool can be used in macros and from the Python console by using the following function:

```
Site = makeSite(objectslist=None, baseobj=None, name="Site")

```

- Creates a `Site` object from `objectslist`, which is a list of objects, or `baseobj`, which is a `Shape` or `Terrain`.

Example:

```
import FreeCAD, Draft, Arch

p1 = FreeCAD.Vector(0, 0, 0)
p2 = FreeCAD.Vector(2000, 0, 0)
baseline = Draft.makeLine(p1, p2)
Wall = Arch.makeWall(baseline, length=None, width=150, height=2000)
FreeCAD.ActiveDocument.recompute()

Building = Arch.makeBuilding([Wall])
Site = Arch.makeSite([Building])

FreeCAD.ActiveDocument.recompute()
FreeCAD.Gui.ActiveDocument.ActiveView.viewIsometric()

```

### Solar diagram

As long as the `pysolar` module is present, a sun path diagram can be added to the site. Set the longitude, latitude and declination angles as appropriate, as well as an adequate scale for the size of your model.

At this time, the diagram serves only informative purposes and is there for visual display. For a sun path diagram that enables visualizing shadows and interactively changing dates and times, the best option is to use an external website that allows uploading 3D models. Some of them support .obj and .stl formats for instance, which can be exported to with FreeCAD.

Please note that Pysolar 0.7 or above is required, and this version only works with Python 3.

```
Site.Longitude = -46.38
Site.Latitude = -23.33
Site.Declination = 30
# Uncomment if you want to show the compass
# Site.ViewObject.Compass = True

Site.ViewObject.SolarDiagram = True
Site.ViewObject.SolarDiagramScale = 10000
FreeCAD.ActiveDocument.recompute()

```

### Solar diagram independent of Site

A sun path diagram can be created with the following function, independently of any site.

```
Node = makeSolarDiagram(longitude, latitude, scale=1, complete=False)

```

- Creates a sun path diagram as a Pivy node, using `longitude` and `latitude`, with an optional `scale`.
- If `complete` is `True`, the 12 months are drawn, which shows the full solar analemma.

```
import FreeCADGui, Arch

Node = Arch.makeSolarDiagram(-46.38, -23.33, scale=10000, complete=True)
FreeCAD.Gui.ActiveDocument.ActiveView.getSceneGraph().addChild(Node)

```

Sketch Building BIM BIM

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
