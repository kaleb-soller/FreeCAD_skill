# Draft BSpline
<!-- source: https://wiki.freecad.org/Draft_BSpline | version: 26.3 | category: User_Documentation -->

Polygon CubicBezCurve Draft

| Draft BSpline |
| Menu location |
|---|
| Drafting → B-Spline 2D Drafting → B-Spline |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| BS |
| Introduced in version |
|---|
| 0.7 |
| See also |
|---|
| Draft Wire, Draft CubicBezCurve, Draft BezCurve |
|  |

## Description

The **Draft BSpline** command creates a B-spline curve from several points.

The Draft BSpline command specifies the *exact points* through which the curve will pass. The Draft BezCurve and the Draft CubicBezCurve commands, on the other hand, use *control points* to define the position and curvature of the spline.

Spline defined by multiple points

## Usage

See also: Draft Tray, Draft Snap and Draft Constrain.

1. There are several ways to invoke the command:

  - Press the B-Spline button.
  - Draft: Select the **Drafting →  B-Spline** option from the menu.
  - BIM: Select the **2D Drafting →  B-Spline** option from the menu.
  - Use the keyboard shortcut: B then S.

2. The **B-Spline** task panel opens. See Options for more information.
3. Pick the first point in the 3D View, or type coordinates and press the  Enter Point button.
4. Pick additional points in the 3D View, or type coordinates and press the  Enter Point button.
5. Press Esc or the Close button to finish the command.

## Options

The single character keyboard shortcuts available in the task panel can be changed. See Draft Preferences. The shortcuts mentioned here are the default shortcuts.

- To manually enter coordinates enter the X, Y and Z component, and press Enter after each. Or you can press the  Enter Point button when you have the desired values. It is advisable to move the pointer out of the 3D View before entering coordinates.
- Typing a value into any input field locks that field automatically: a lock icon appears in the spinbox and the 3D cursor no longer updates that value. Locked fields also constrain the cursor in the 3D view. Click the lock icon, double-click the field, or clear the value to unlock it. introduced in 26.3
- Press R or click the **Relative** checkbox to toggle relative mode. If relative mode is on, coordinates are relative to the last point, if available, else they are relative to the coordinate system origin.
- Press G or click the **Global** checkbox to toggle global mode. If global mode is on, coordinates are relative to the global coordinate system, else they are relative to the working plane coordinate system.
- Press F or click the **Filled** or **Make face** checkbox to toggle make face mode. If make face mode is on, the created spline will have Data**Make Face** set to `true` and have a filled face, provided it is closed and does not self-intersect. A self-intersecting spline with a face will not display properly, for such a spline Data**Make Face** must be set to `false`.
- Press N or click the **Continue** checkbox to toggle continue mode. If continue mode is on, the command will restart after using  Finish or  Close, or after creating a closed spline by snapping to the first point of the spline, allowing you to continue creating splines.
- Press / or the  Undo button to undo the last point.
- Press A or the  Finish button to finish the command and leave the spline open.
- Press O or the  Close button to finish the command and close the spline. A closed spline can also be created by snapping to the first point of the spline.
- Press W or the  Wipe button to delete the curve segments already placed, but keep working from the last point.
- Press U or the Set Working Plane button to adjust the current working plane in the orientation defined by the last and the previous point.
- Press S to switch Draft snapping on or off.
- Press Esc or the Close button to finish the command.

## Notes

- A Draft BSpline can be edited with the Draft Edit command.
- A Draft BSpline can be converted to a Draft Wire with the Draft WireToBSpline command.

## Properties

See also: Property View.

A Draft BSpline object is derived from a Part Part2DObject or a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Attachment

The object has the same attachment properties as a Part Part2DObject.

Draft

- Data**Area** (`Area`): (read-only) specifies the area of the face of the spline. The value will be `0.0` if Data**Make Face** if `false` or the face cannot be created.
- Data**Closed** (`Bool`): specifies if the spline is closed or not. If the spline is initially open this value is `false`, setting it to `true` will draw a curve segment to close the spline. If the spline is initially closed this value is `true`, setting it to `false` will remove the last curve segment and make the spline open.
- Data**Make Face** (`Bool`): specifies if the spline makes a face or not. If it is `true` a face is created, otherwise only the perimeter is considered part of the object. This property only works if Data**Closed** is `true` and if the spline does not self-intersect.
- Data**Parameterization** (`Float`): affects the shape of the spline.
- Data**Points** (`VectorList`): specifies the points of the spline in its local coordinate system.

### View

Draft

- View**Arrow Size** (`Length`): specifies the size of the symbol displayed at the end of the spline.
- View**Arrow Type** (`Enumeration`): specifies the type of symbol displayed at the end of the spline, which can be `Dot`, `Circle`, `Arrow`, `Tick` or `Tick-2`.
- View**End Arrow** (`Bool`): specifies whether to show a symbol at the end of the spline, so it can be used as an annotation line.
- View**Pattern** (`Enumeration`): specifies the Draft Pattern with which to fill the face of the closed spline. This property only works if Data**Make Face** is `true` and if View**Display Mode** is `Flat Lines`.
- View**Pattern Size** (`Float`): specifies the size of the Draft Pattern.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To create a Draft BSpline use the `make_bspline` method of the Draft module.

```
bspline = make_bspline(pointslist, closed=False, placement=None, face=None, support=None)
bspline = make_bspline(Part.Wire, closed=False, placement=None, face=None, support=None)

```

- Creates a `bspline` object from the given list of points, `pointslist`.

  - Each point in the list is defined by its `FreeCAD.Vector`, with units in millimeters.
  - Alternatively, the input can be a `Part.Wire`, from which points are extracted.

- If `closed` is `True`, or if the first and last points are identical, the spline is closed.
- If `placement` is `None` the spline is created at the origin.
- If `face` is `True`, and the spline is closed, the spline will make a face, that is, it will appear filled.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

p1 = App.Vector(0, 0, 0)
p2 = App.Vector(1000, 1000, 0)
p3 = App.Vector(2000, 0, 0)

spline1 = Draft.make_bspline([p1, p2, p3], closed=False)
spline2 = Draft.make_bspline([p1, 2*p3, 1.3*p2], closed=False)
spline3 = Draft.make_bspline([1.3*p3, p1, -1.7*p2], closed=False)

doc.recompute()

```

Polygon CubicBezCurve Draft Draft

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
