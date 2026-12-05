# Draft ShapeString
<!-- source: https://wiki.freecad.org/Draft_ShapeString | version: 26.3 | category: User_Documentation -->

Facebinder Hatch Draft

| Draft ShapeString |
| Menu location |
|---|
| Drafting → Shape From Text Annotation → Shape From Text |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.14 |
| See also |
|---|
| Draft Text, Draft Label, Part Extrude |
|  |

## Description

The **Draft ShapeString** command creates a compound shape that represents a text string. This shape can be used to create 3D letters with the Part Extrude command.

The Draft ShapeString command is not intended for standard text annotations. The Draft Text command or the Draft Label command should be used for that purpose.

Single point required to position the ShapeString

## Usage

For Windows users: please read the Font file selection on Windows paragraph first.

1. There are several ways to invoke the command:

  - Press the Shape From Text button.
  - Draft: Select the **Drafting →  Shape From Text** option from the menu.
  - BIM: Select the **Annotation →  Shape From Text** option from the menu.

2. The **ShapeString** task panel opens.
3. Click a point in the 3D View, or enter coordinates.
4. Optionally click the **Global** checkbox to toggle global mode. If global mode is on, coordinates are relative to the global coordinate system, else they are relative to the working plane coordinate system. introduced in 1.1
5. Optionally press the Reset Point button to reset the point to the origin of the current coordinate system.
6. Specify the **Height**.
7. Enter the **String** or **Text**
8. To select the font do one of the following:

  - Enter a file path in the **Font file** input box.
  - Press the ... button and select a file.

9. Press the OK button to finish the command.
10. Optionally change the Data**Justification** of the ShapeString. See Properties.

## Options

- Press Esc or the Cancel button to abort the command.

## Relative file path

introduced in 1.1

It is possible to specify a relative path for the font file. For this the FreeCAD document must have been saved at least once.

Some examples:

- ./SomeFont.ttf: The font file is in the same directory as the document.
- ./MyDirectory/SomeFont.ttf: The font file is in the MyDirectory sub-directory of the document directory.
- ../SomeFont.ttf: The font file is in the parent directory of the document directory.

## Font file selection on Windows

On Windows access to the default font folder is restricted. This affects the font file selection for ShapeStrings. These are the cases in FreeCAD where a font file for ShapeStrings can be specified: in the ShapeString task panel, when changing the Data**Font File** property of a ShapeString, and, 1.0 and below, when specifying the default font file in the Draft Preferences.

Pressing the ... button and then selecting a file from the default Windows font folder is not possible when using the native file dialog. There are a number of workarounds:

- Make sure **DontUseNativeFontDialog** is set to `true`, which is the default value for this preference. This will only call a different, non-native, file dialog when pressing the ... button in the ShapeString task panel. With this file dialog the default Windows font folder can be accessed.
- Change **DontUseNativeDialog** to `true`. This instructs FreeCAD to always use the non-native file dialog.
- Specify the font file in the input box. You can of course type the full path or copy-paste the path from the Windows File Explorer. But there is also another way to enter the path. If you enter `C:\` a dropdown list will appear. Select `Windows` from that list and add `\F`. Select `Fonts` from the new dropdown list. Finally add `\` and the first letter(s) of the font file, and then select it from the dropdown list.
- Create a custom folder for your font files.

See the Preferences paragraph below for the location of the mentioned preferences.

## Notes

- A Draft ShapeString can be edited by double-clicking it in the Tree View.
- Supported fonts include TrueType Collection (.ttc, introduced in 1.1), TrueType (.ttf), OpenType (.otf) and Type 1 (.pfb). Note that only the first font in a TrueType Collection file can be used.
- The command is restricted to left-to-right text. Right-to-left and top-to-bottom text are not supported.
- Very small text heights may result in deformed character shapes due to loss of detail in scaling.
- Fonts can generate problematic geometry. This is because font contours are allowed to overlap and have small gaps. These conditions are considered errors in wires used to define faces.
- Draft ShapeStrings can also be created with the Macro Fonts Win10 PYMP.
- To create Draft ShapeStrings arranged in a circular fashion use the Macro FCCircularText.

## Tutorials

- Draft ShapeString tutorial: extrude a ShapeString, position it in 3D space, and create an engraving in another body.
- How to use ShapeStrings in PartDesign

## Preferences

See also: Preferences Editor, Draft Preferences and Std DlgParameter.

- For Windows users:

  - Set **Tools → Edit Parameters → BaseApp → Preferences → Dialog → DontUseNativeFontDialog** to `true` to use the non-native file dialog when selecting a font file from the ShapeString task panel.
  - Alternatively, set **Tools → Edit Parameters → BaseApp → Preferences → Dialog → DontUseNativeDialog** to `true` to always use the non-native file dialog.

## Properties

See also: Property View.

A Draft ShapeString object is derived from a Part Part2DObject and inherits all its properties. It also has the following additional properties:

### Data

Draft

- Data**Font File** (`File`): Font file name.
- Data**Fuse** (`Bool`): Fuse faces if faces overlap, usually not required (can be very slow). Ignored if Data**Make Face** is `false`. introduced in 1.0
- Data**Justification** (`Enumeration`): Horizontal and vertical alignment. Options: `Top-Left`, `Top-Center`, `Top-Right`, `Middle-Left`, `Middle-Center`, `Middle-Right`, `Bottom-Left`, `Bottom-Center`, `Bottom-Right`. introduced in 1.0
- Data**Justification Reference** (`Enumeration`): Height reference used for justification. Options: `Cap Height`, `Shape Height`. The shape height depends on the characters in Data**String**. introduced in 1.0
- Data**Keep Left Margin** (`Bool`): Keep left margin and leading white space when justification is left. introduced in 1.0
- Data**Make Face** (`Bool`): Fill letters with faces.
- Data**Oblique Angle** (`Angle`): Oblique (slant) angle. Must be in the -80° to +80° range. introduced in 1.0
- Data**Scale To Size** (`Bool`): Scale to ensure cap height is equal to size. If set to `false`, depending on the font, cap height will not match Data**Size** exactly. introduced in 1.0
- Data**Size** (`Length`): Height of text.
- Data**String** (`String`): Text string. A ShapeString can only display a single text line.
- Data**Tracking** (`Distance`): Inter-character spacing. introduced in 1.0: The property type has been updated.

The height of the red rectangle (solid line) is equal to the cap height.
 The height of the green rectangle (dashed line) is equal to the shape height.
 The corners, the midpoints of the edges, and the center of the rectangles
 match the 9 justification options: Top-Left to Bottom-Right.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To create a Draft ShapeString use the `make_shape_string` method (introduced in 26.3) of the Draft module. This method replaces the deprecated `make_shapestring` method.

```
shape_string = make_shape_string(string, fontfile, size=100, tracking=0)

```

- Creates a `shape_string` compound shape using the specified `string` and the full path of a supported `fontfile`.
- `size` is the height of the resulting text in millimeters.
- `tracking` is the inter-character spacing in millimeters.

The placement of the ShapeString can be changed by overwriting its `Placement` attribute, or by individually overwriting its `Placement.Base` and `Placement.Rotation` attributes.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

font1 = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
font2 = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
font3 = "/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf"

S1 = Draft.make_shape_string("This is a sample text", font1, 200)

S2 = Draft.make_shape_string("Inclined text", font2, 200, 10)

zaxis = App.Vector(0, 0, 1)
p2 = App.Vector(-1000, 500, 0)
place2 = App.Placement(p2, App.Rotation(zaxis, 45))
S2.Placement = place2

S3 = Draft.make_shape_string("Upside-down text", font3, 200, 10)
S3.Placement.Base = App.Vector(0, -1000, 0)
S3.Placement.Rotation = App.Rotation(zaxis, 180)

doc.recompute()

```

Facebinder Hatch Draft Draft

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
