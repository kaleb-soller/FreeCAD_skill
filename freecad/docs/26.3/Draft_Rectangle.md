# Draft Rectangle
<!-- source: https://wiki.freecad.org/Draft_Rectangle | version: 26.3 | category: User_Documentation -->

Ellipse Polygon Draft

| Draft Rectangle |
| Menu location |
|---|
| Drafting → Rectangle 2D Drafting → Rectangle |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| RE |
| Introduced in version |
|---|
| 0.7 |
| See also |
|---|
| *None* |
|  |

## Description

The **Draft Rectangle** command creates a rectangle on the current working plane from two points.

The corners of a Draft Rectangle can be filleted (rounded) or chamfered by changing its Data**Fillet Radius** or Data**Chamfer Size** respectively. It is also possible to subdivide a Draft Rectangle by changing its Data**Columns** and/or Data**Rows** property.

Rectangle defined by two points

## Usage

See also: Draft Tray, Draft Snap and Draft Constrain.

1. There are several ways to invoke the command:

  - Press the Rectangle button.
  - Draft: Select the **Drafting →  Rectangle** option from the menu.
  - BIM: Select the **2D Drafting →  Rectangle** option from the menu.
  - Use the keyboard shortcut: R then E.

2. The **Rectangle** task panel opens. See Options for more information.
3. Pick the first point in the 3D View, or type coordinates and press the  Enter Point button.
4. Pick the second point in the 3D View, or type coordinates and press the  Enter Point button. This point must not be constrained to the X, Y or Z axis.

## Options

The single character keyboard shortcuts available in the task panel can be changed. See Draft Preferences. The shortcuts mentioned here are the default shortcuts.

- To manually enter coordinates enter the X, Y and Z component, and press Enter after each. Or you can press the  Enter Point button when you have the desired values. It is advisable to move the pointer out of the 3D View before entering coordinates.
- Typing a value into any input field locks that field automatically: a lock icon appears in the spinbox and the 3D cursor no longer updates that value. Locked fields also constrain the cursor in the 3D view. Click the lock icon, double-click the field, or clear the value to unlock it. introduced in 26.3
- Press R or click the **Relative** checkbox to toggle relative mode. If relative mode is on, the coordinates of the second point are relative to the first point, else they are relative to the coordinate system origin.
- Press G or click the **Global** checkbox to toggle global mode. If global mode is on, coordinates are relative to the global coordinate system, else they are relative to the working plane coordinate system.
- Press F or click the **Filled** or **Make face** checkbox to toggle make face mode. If make face mode is on, the created rectangle will have Data**Make Face** set to `true` and have a filled face.
- Press N or click the **Continue** checkbox to toggle continue mode. If continue mode is on, the command will restart after finishing, allowing you to continue creating rectangles.
- Press S to switch Draft snapping on or off.
- Press Esc or the Close button to abort the command.

## Notes

- A Draft Rectangle can be edited with the Draft Edit command.

## Preferences

See also: Preferences Editor and Draft Preferences.

- If the **Edit → Preferences → Draft → General → Create Part primitives if possible** option is checked, the command will create a Part Plane instead of a Draft Rectangle.

## Properties

See also: Property View.

A Draft Rectangle object is derived from a Part Part2DObject and inherits all its properties. It also has the following additional properties:

### Data

Draft

- Data**Area** (`Area`): (read-only) specifies the area of the face of the rectangle. The value will be `0.0` if Data**Make Face** if `false`.
- Data**Chamfer Size** (`Length`): specifies the length of the chamfers at the corners of the rectangle.
- Data**Columns** (`Integer`): specifies the number of equal-sized columns in which the rectangle is divided.
- Data**Fillet Radius** (`Length`): specifies the radius of the fillets at the corners of the rectangle.
- Data**Height** (`Distance`): specifies the height of the rectangle.
- Data**Length** (`Distance`): specifies the length of the rectangle.
- Data**Make Face** (`Bool`): specifies if the rectangle makes a face or not. If it is `true` a face is created, otherwise only the perimeter is considered part of the object.
- Data**Rows** (`Integer`): specifies the number of equal-sized rows in which the rectangle is divided.

### View

Draft

- View**Pattern** (`Enumeration`): specifies the Draft Pattern with which to fill the face of the rectangle. This property only works if Data**Make Face** is `true` and if View**Display Mode** is `Flat Lines`.
- View**Pattern Size** (`Float`): specifies the size of the Draft Pattern.
- View**Texture Image** (`File`): specifies the path of the image file to be mapped onto the face of the rectangle. Blanking this property will remove the image. The rectangle should have the same proportions as the image to avoid distortions.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To create a Draft Rectangle use the `make_rectangle` method of the Draft module.

```
rectangle = make_rectangle(length, height, placement=None, face=None, support=None)

```

- Creates a `rectangle` object with `length` in the X direction and `height` in the Y direction, with units in millimeters.
- If `placement` is `None` the rectangle is created at the origin and the length will be parallel to the X axis.
- If `face` is `True`, the rectangle will make a face, that is, it will appear filled.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

rectangle1 = Draft.make_rectangle(4000, 1000)
rectangle2 = Draft.make_rectangle(1000, 4000)

zaxis = App.Vector(0, 0, 1)
p3 = App.Vector(1000, 1000, 0)
place3 = App.Placement(p3, App.Rotation(zaxis, 45))

rectangle3 = Draft.make_rectangle(3500, 250, placement=place3)

doc.recompute()

```

Ellipse Polygon Draft Draft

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
