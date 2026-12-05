# Draft Shape2DView
<!-- source: https://wiki.freecad.org/Draft_Shape2DView | version: 26.3 | category: User_Documentation -->

FlipDimension UpdateShape2DView Draft

| Draft Shape2DView |
| Menu location |
|---|
| Modification → Shape 2D View |
| Workbenches |
|---|
| Draft |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Draft UpdateShape2DView, TechDraw ProjectShape |
|  |

## Description

The **Draft Shape2DView** command creates 2D projections from selected objects, usually 3D solids or Arch SectionPlanes. The projections are placed in the 3D View.

Draft Shape2DView projections can be displayed on a TechDraw Workbench page using the TechDraw DraftView command. Alternatively the TechDraw Workbench offer its own projection commands. But these create projections that are only displayed on the drawing page and not in the 3D View.

Projection of solid shapes onto the XY-plane

## Usage

1. Optionally rotate the 3D View. The camera direction in the 3D View determines the projection vector. For example, a top view will project onto the XY-plane. The projection vector is ignored for projections created from Arch SectionPlanes.
2. Optionally select one or more objects.
3. There are several ways to invoke the command:

  - Press the Shape 2D View button.
  - Select the **Modification →  Shape 2D View** option from the menu.

4. If you have not yet selected an object: select an object in the 3D View.
5. The projected objects are created on the XY-plane.

## How to produce plans and sections with different linewidths

Drawings with different linewidths for viewed and cut lines can easily be produced by using two shape2Dview objects from a same Arch SectionPlane. One of the shape2Dview objects has its projection mode set to **Solid**, which renders the viewed lines, and another set to **Cut lines** or **Cut faces** to render the cut lines. The two shape2Dviews are then placed at the same location, one on top of the other.

## Properties

See also: Property View.

A Draft Shape2DView object is derived from a Part Part2DObject and inherits all its properties. It also has the following additional properties:

### Data

Draft

- Data**Auto Update** (`Bool`): specifies if the projection should be automatically recomputed if the Data**Base** object changes. Selecting `false` can be useful if there are many Draft Shape2DViews in a document or if they are complex. If set to `false` the Draft UpdateShape2DView command must be used to update the projection.
- Data**Base** (`Link`): specifies the object to be projected.
- Data**Clip** (`Bool`): if this is True, the contents are clipped to the borders of the section plane, if applicable. This overrides the base object's Clip property.
- Data**Face Numbers** (`IntegerList`): specifies the indices of the faces to be projected. Only works if Data**Projection Mode** is `Individual Faces`.
- Data**Fuse Arch** (`Bool`): specifies if BIM objects of the same type and material are fused or not.
- Data**Hidden Lines** (`Bool`): specifies if hidden lines are shown or not.
- Data**In Place** (`Bool`): only works if the selected object is an Arch SectionPlane, and Data**Projection Mode** is `Cutlines` or `Cutfaces`, specifies if the projection will appear co-planar with the section plane.
- Data**Projection** (`Vector`): specifies the direction of the projection. Ignored if Data**Base** is an Arch SectionPlane.
- Data**Projection Mode** (`Enumeration`): specifies the projection mode. The following modes are available:

  - `Solid`: projects the entire selected object.
  - `Individual Faces`: only projects the faces in the Data**Face Numbers** list.
  - `Cutlines`: only works if the selected object is an Arch SectionPlane, projects only the edges cut by the section plane.
  - `Cutfaces`: only works if the selected object is an Arch SectionPlane, projects the areas cut through solids by the section plane as faces.
  - `Solid faces`: projects the entire selected object by cutting faces one by one. Can be used if the `Solid` mode gives wrong results.

- Data**Segment Length** (`Float`): specifies the size in millimeters of linear segments if Data**Tessellation** is `true`.
- Data**Tessellation** (`Bool`): specifies if tessellation should be performed. Tessellation means that curves are replaced by sequences of line segments. This can be computationally intensive if the Data**Segment Length** is too short.
- Data**Visible Only** (`Bool`): specifies if the projection should only be recomputed if it is visible.
- Data**Exclusion Points** (`Vector list`): A list of exclusion points. Any edge passing through any of those points will not be drawn.
- Data**Exclusion Names** (`String list`): A list of object names. Any viewed or cut child object with a name in that list will not be drawn. introduced in 0.21

### View

Draft

- View**Pattern** (`Enumeration`): specifies the Draft Pattern with which to fill the projected faces of solids in the Draft Shape2DView. This property only works if Data**Projection Mode** is `Cutfaces` and if View**Display Mode** is `Flat Lines`.
- View**Pattern Size** (`Float`): specifies the size of the Draft Pattern.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To create a 2D projection use the `make_shape2dview` method of the Draft module.

```
shape2dview = make_shape2dview(baseobj, projectionVector=None, facenumbers=[])

```

- `baseobj` is the object to be projected.
- `projectionVector` is the projection vector. If not supplied the Z axis is used.
- `facenumbers` is a list of face numbers (0-based). If supplied only these faces are considered.
- `shape2dview` is returned with the created 2D projection.

Change the `ProjectionMode` property of the created object if required. It can be: `"Solid"`, `"Individual Faces"`, `"Cutlines"`, `"Cutfaces"` or `"Solid faces"`.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

box = doc.addObject("Part::Box", "Box")
box.Length = 2300
box.Width = 500
box.Height = 1000

shape1 = Draft.make_shape2dview(box)

shape2 = Draft.make_shape2dview(box, App.Vector(1, -1, 1))

shape3 = Draft.make_shape2dview(box, App.Vector(-1, 1, 1), [0, 5])
shape3.ProjectionMode = "Individual Faces"

doc.recompute()

```

FlipDimension UpdateShape2DView Draft Draft

- **Drafting:** Line, Polyline, Fillet, Arc, Arc From 3 Points, Circle, Ellipse, Rectangle, Polygon, B-Spline, Cubic Bézier Curve, Bézier Curve, Point, Facebinder, ShapeString, Hatch
- **Annotation:** Text, Dimension, Label, Annotation Styles, Annotation Scale
- **Modification:** Move, Rotate, Scale, Mirror, Offset, Trimex, Stretch, Clone, Array, Polar Array, Circular Array, Path Array, Path Link Array, Point Array, Point Link Array, Twisted Path Array, Twisted Path Link Array, Edit, Highlight Subelements, Join, Split, Upgrade, Downgrade, Convert Wire/B-Spline, Draft to Sketch, Set Slope, Flip Dimension, Shape 2D View, Force 2D View Update

---

- **Draft Tray:** Working Plane, Set Style, Toggle Construction Mode, AutoGroup
- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid

---

- **Miscellaneous:** Apply Current Style, New Layer, Manage Layers, New Named Group, SelectGroup, Add to Layer, Add to Group, Add to Construction Group, Toggle Wireframe, Working Plane Proxy, Heal, Show Snap Toolbar
- **Additional:** Constraining, Pattern, Preferences, Import Export Preferences, DXF/DWG, SVG, OCA, DAT
- **Context menu:**

  - **Most objects:** Edit
  - **Layer container:** Add New Layer, Reassign Properties of All Layers, Merge Layer Duplicates
  - **Layer:** Activate Layer, Reassign Properties of Layer, Select Layer Contents
  - **Text and label:** Open Links
  - **Wire:** Flatten
  - **Working plane proxy:** Save Camera View, Save Visibility of Objects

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
