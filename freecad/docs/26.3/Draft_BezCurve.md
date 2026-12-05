# Draft BezCurve
<!-- source: https://wiki.freecad.org/Draft_BezCurve | version: 26.3 | category: User_Documentation -->

CubicBezCurve Point Draft

| Draft BezCurve |
| Menu location |
|---|
| Drafting → Bézier Tools → Bézier Curve 2D Drafting → Bézier Curve |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| BZ |
| Introduced in version |
|---|
| 0.14 |
| See also |
|---|
| Draft CubicBezCurve, Draft BSpline |
|  |

## Description

The **Draft BezCurve** command creates a Bézier curve from several points.

The command creates a single Bézier curve with a Data**Degree** that is `number_of_points - 1`. It can be transformed into a piecewise Bézier curve by reducing this property.

The Draft BezCurve and the Draft CubicBezCurve commands use *control points* to define the position and curvature of the spline. The Draft BSpline command, on the other hand, specifies the *exact points* through which the curve will pass.

Bézier curve defined by multiple points

## Usage

See also: Draft Tray, Draft Snap and Draft Constrain.

1. There are several ways to invoke the command:

  - Press the Bézier Curve button.
  - Draft: Select the **Drafting → Bézier Tools →  Bézier Curve** option from the menu.
  - BIM: Select the **2D Drafting →  Bézier Curve** option from the menu.
  - Use the keyboard shortcut: B then Z.

2. The **Bézier Curve** task panel opens. See Options for more information.
3. Pick the first point in the 3D View, or type coordinates and press the  Enter Point button.
4. Pick additional points in the 3D View, or type coordinates and press the  Enter Point button.
5. Press Esc or the Close button to finish the command.

## Options

The single character keyboard shortcuts available in the task panel can be changed. See Draft Preferences. The shortcuts mentioned here are the default shortcuts.

- To manually enter coordinates enter the X, Y and Z component, and press Enter after each. Or you can press the  Enter Point button when you have the desired values. It is advisable to move the pointer out of the 3D View before entering coordinates.
- Press R or click the **Relative** checkbox to toggle relative mode. If relative mode is on, coordinates are relative to the last point, if available, else they are relative to the coordinate system origin.
- Press G or click the **Global** checkbox to toggle global mode. If global mode is on, coordinates are relative to the global coordinate system, else they are relative to the working plane coordinate system.
- Press F or click the **Filled** or **Make face** checkbox to toggle make face mode. If make face mode is on, the created curve will have Data**Make Face** set to `true` and have a filled face, provided it is closed and does not self-intersect. A self-intersecting curve with a face will not display properly, for such a curve Data**Make Face** must be set to `false`.
- Press N or click the **Continue** checkbox to toggle continue mode. If continue mode is on, the command will restart after using  Finish or  Close, or after creating a closed curve by snapping to the first point of the curve, allowing you to continue creating curves.
- Press / or the  Undo button to undo the last point.
- Press A or the  Finish button to finish the command and leave the curve open.
- Press O or the  Close button to finish the command and close the curve. A closed curve can also be created by snapping to the first point of the curve.
- Press W or the  Wipe button to delete the segments already placed, but keep working from the last point.
- Press U or the Set Working Plane button to adjust the current working plane in the orientation defined by the last and the previous point.
- Press S to switch Draft snapping on or off.
- Press Esc or the Close button to finish the command.

## Notes

- A Draft BezCurve can be edited with the Draft Edit command.
- OpenCascade, and therefore FreeCAD, does not support Bézier curves of degrees larger than 25. This should not be a problem in practice, as most users typically use Bézier curves of degrees 3 to 5.

## Properties

See also: Property View.

A Draft BezCurve object is derived from a Part Part2DObject or a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

The object has the same attachment properties as a Part Part2DObject.

Draft

- Data**Area** (`Area`): (read-only) specifies the area of the face of the curve. The value will be `0.0` if Data**Make Face** if `false` or the face cannot be created.
- Data**Closed** (`Bool`): specifies if the curve is closed or not. If the curve is initially open this value is `false`, setting it to `true` will draw a segment to close the curve. If the curve is initially closed this value is `true`, setting it to `false` will remove the last segment and make the curve open.
- Data**Continuity** (`IntegerList`): (read-only) specifies the continuity of the curve.
- Data**Degree** (`Integer`): specifies the degree of the curve.
- Data**Length** (`Length`): (read-only) specifies the total length of the curve.
- Data**Make Face** (`Bool`): specifies if the curve makes a face or not. If it is `true` a face is created, otherwise only the perimeter is considered part of the object. This property only works if Data**Closed** is `true` and if the curve does not self-intersect.
- Data**Points** (`VectorList`): specifies the control points of the curve in its local coordinate system.

### View

Draft

- View**Arrow Size** (`Length`): specifies the size of the symbol displayed at the end of the curve.
- View**Arrow Type** (`Enumeration`): specifies the type of symbol displayed at the end of the curve, which can be `Dot`, `Circle`, `Arrow`, `Tick` or `Tick-2`.
- View**End Arrow** (`Bool`): specifies whether to show a symbol at the end of the curve, so it can be used as an annotation line.
- View**Pattern** (`Enumeration`): specifies the Draft Pattern with which to fill the face of the closed curve. This property only works if Data**Make Face** is `true` and if View**Display Mode** is `Flat Lines`.
- View**Pattern Size** (`Float`): specifies the size of the Draft Pattern.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To create a Draft BezCurve use the `make_bezcurve` method of the Draft module.

```
bezcurve = make_bezcurve(pointslist, closed=False, placement=None, face=None, support=None, degree=None)
bezcurve = make_bezcurve(Part.Wire, closed=False, placement=None, face=None, support=None, degree=None)

```

- Creates a `bezcurve` object with the given list of points, `pointslist`.

  - Each point in the list is defined by its `FreeCAD.Vector`, with units in millimeters.
  - Alternatively, the input can be a `Part.Wire`, from which points are extracted.

- If `closed` is `True`, or if the first and last points are identical, the curve is closed.
- If `placement` is `None` the curve is created at the origin.
- If `face` is `True`, and the curve is closed, the curve will make a face, that is, it will appear filled.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

p1 = App.Vector(0, 0, 0)
p2 = App.Vector(1000, 1000, 0)
p3 = App.Vector(2000, 0, 0)
p4 = App.Vector(1500, -2000, 0)

bezcurve1 = Draft.make_bezcurve([p1, p2, p3, p4], closed=True)
bezcurve2 = Draft.make_bezcurve([p4, 1.3*p2, p1, 4.1*p3], closed=True)
bezcurve3 = Draft.make_bezcurve([1.7*p3, 1.5*p4, 2.1*p2, p1], closed=True)

doc.recompute()

```

CubicBezCurve Point Draft Draft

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
