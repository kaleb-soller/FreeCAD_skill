# TechDraw LengthDimension
<!-- source: https://wiki.freecad.org/TechDraw_LengthDimension | version: 26.3 | category: User_Documentation -->

Dimension HorizontalDimension TechDraw

| TechDraw LengthDimension |
| Menu location |
|---|
| TechDraw → Dimensions → Length Dimension |
| Workbenches |
|---|
| TechDraw |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| TechDraw HorizontalDimension, TechDraw VerticalDimension |
|  |

## Description

The **TechDraw LengthDimension** tool adds a linear dimension to a View. The dimension may be the distance between two points, the length of a straight edge, the perpendicular distance between two edges, or the perpendicular distance between a point and an edge.

Length dimension taken from two points

## Usage

1. Select the points and/or edges which define your measurement. The geometry may be selected in the 3D View (first two options) or in the drawing (all options):

  - Select two points.
  - Select a single straight edge.
  - Select two edges. If both edges are straight they must be parallel. This will produce a perpendicular dimension if an endpoint of one of the edges has a perpendicular projection on the other edge (the resultant point must lie on the actual edge). If multiple solutions are possible, the endpoint that is closest to its projected point is used. If there is no valid perpendicular projection, the dimension will be the distance between the nearest endpoints of the edges.
  - Select a point and an edge. This will produce a perpendicular dimension. In 0.21 and below the dimension will only be perpendicular if the point has a perpendicular projection on the actual edge. Else the dimension will be the distance between the point and the nearest endpoint of the edge.

2. If you have selected geometry in the 3D View: add the correct TechDraw View to the selection by selecting it in the Tree View.
3. There are several ways to invoke the tool:

  - introduced in 1.0: If the **Dimensioning tools** preference is set to `Single tool` (default): press the down arrow to the right of the  button and select the ** Length Dimension** option from the dropdown.
  - If this preference has a different value (and in 0.21 and below): press the Length Dimension button.
  - Select the **TechDraw → Dimensions →  Length Dimension** option from the menu.

4. A dimension is added to the View.
5. The dimension may be dragged to the desired position.
6. If needed, add tolerances as described on this page.

### Display 3D measurement

The dimension will initially display the projected measurement (i.e. as shown in the drawing). If required, and if the dimension is based on 3D references, it can be changed to the actual 3D measurement by changing its Data**Measure Type** property to `True`. To base a dimension on 3D references select geometry from the 3D View at creation time, or use the TechDraw DimensionRepair tool to update existing dimensions.

### Change properties

To change the properties of a dimension object either double-click it in the drawing or in the Tree View. This will open the Dimension task panel.

## Dimension task panel

The dimension task panel offers the following settings:

### Dimension

- **Number of decimals**: Changes the number of decimals in the next input field.

- **Format specifier**: How the dimension value will be formatted. By default the specifier is `%.xw` where `x` is the number of decimals and trailing zeros are removed. For the formatting syntax see this Wikipedia page. There is also an additional `%.xf` format that prints the number of decimals without removing trailing zeros.

- **Arbitrary text**: If checked, the dimension is replaced by the content of the **Format specifier** field.

- **Reference**: If checked, the dimension value is enclosed in parenthesis to indicate it is for reference only.

### Tolerancing

- **Theoretically exact**: If checked, the dimension is specified as theoretically exact. As such, it shall not have any tolerances. The dimension will be displayed with a frame around the value:

- **Equal tolerance**: If checked, the over- and undertolerance are equal and the negated value of the overtolerance is used as undertolerance. The display will be , otherwise it will be .

- **Overtolerance**: The amount by which the dimension may be larger.

- **Undertolerance**: The amount by which the dimension may be smaller.

- **Overtolerance format specifier**: How the overtolerance value will be formatted. By default the specifier is `%.xw` where `x` is the number of decimals. For the formatting syntax see this Wikipedia page.

- **Undertolerance format specifier**: How the undertolerance value will be formatted. By default the specifier is `%.xw` where `x` is the number of decimals. For the formatting syntax see this Wikipedia page.

- **Arbitrary tolerance text**: If checked, the tolerances are replaced by the content of the **Overtolerance format specifier** and **Undertolerance format specifier** fields.

### Display Style

- **Flip arrowheads**: Flips the direction of the dimension line arrows. By default they are inside the dimension line/arc and point outwards.

- **Color**: The color for lines and text.

- **Font size**: The dimension text size.

- **Drawing style**: The standard (and its style) according to which the dimension is drawn. See the property **Standard And Style** for details.

### Lines

- **Override angles**: If checked, the usual angles for the dimension line and extension lines will be overridden by the specified values.

- **Dimension line angle**: Override value for angle of dimension line with view X-axis (in degrees).

- **Use Default**: Set dimension line angle to the usual angle.

- **Use Selection**: Set dimension line angle to match the angle of the selected edge (or 2 vertices) in the view.

- **Extension line angle**: Override value for angle of extension lines with view X-axis (in degrees).

- **Use Default**: Set extension line angle to the usual angle.

- **Use Selection**: Set extension line angle to match the angle of the selected edge (or 2 vertices) in the view.

## Limitations

Dimension objects are vulnerable to the "topological naming problem (TNP)". This means that if you modify the 3D geometry, the faces and edges of the model may be renamed internally. If a dimension is attached to an edge that is then modified, the dimension may break. In general, it is not possible to keep the projected 2D dimensions synchronized with the actual 3D objects.

Therefore, it is recommended that dimensions be added when the 3D model is no longer being modified. Alternatively dimensions can reference edges from the 3D model, this can make them more TNP resistant. See TechDraw DimensionRepair.

## Notes

- **Edge selection**. Edges can be difficult to select. You can adjust the selection area for edges by changing the Edge Fuzz preference.
- **Decimal places**. Dimensions use the global decimal places setting by default. This can be changed in the preferences or by changing the FormatSpec property.

## Properties

### Data

Base

- Data**References 2D** (`LinkSubList`): The 2D drawing View object(s) on which the measurement is based. Used if Data**Measure Type** is `Projected`.
- Data**References 3D** (`LinkSubList`): The 3D object(s) on which the measurement is based. Used if Data**Measure Type** is `True`.
- Data**Type** (`Enumeration`): Length, radius, diameter, etc. Not normally manipulated by the end user.
- Data**Measure Type** (`Enumeration`): How the measurement is performed.

:
: `True` - based on 3D geometry.
: `Projected` - based on 2D drawing View geometry.

- Data**Theoretical Exact** (`Bool`): Specifies a theoretically exact (or basic) dimension.

:
: `false` - a common dimension by default, possibly with tolerances.
: `true` - a theoretical value. As such, it shall not bear any tolerances. The dimension will be displayed by a frame around the value:

- Data**Equal Tolerance** (`Bool`): If over- and undertolerance are equal. Then the negated value of the overtolerance is used as undertolerance.

:
: `true` - the negated value of the Data**Over Tolerance** is used as Data**Under Tolerance**. The display will be
: `false` - the Data**Under Tolerance** is taken into account. The display will be

- Data**Over Tolerance** (`QuantityConstraint`): The amount by which the dimension may be larger.
- Data**Under Tolerance** (`QuantityConstraint`): The amount by which the dimension may be smaller.
- Data**Inverted** (`Bool`): Marks whether the dimension represents a common or an inverted value.

:
: `false` - the ordinary value is used. For length it is a positive number, for angle the oblique value (0° - 180°).
: `true` - the inverted value is used. For length a negative number, for angle the reflex value (180° - 360°).

- Data**X** (`Distance`): Horizontal position of the dimension text relative to the View.
- Data**Y** (`Distance`): Vertical position of the dimension text relative to the View.
- Data (Hidden)**Lock Position** (`Bool`): Locks the position of the dimension text when `true`.
- Data (Hidden)**Rotation** (`Angle`): Read only.
- Data (Hidden)**Scale Type** (`Enumeration`): Read only.
- Data (Hidden)**Scale** (`FloatConstant`): Read only.
- Data (Hidden)**Caption** (`String`): Not used.

Format

- Data**Format Spec** (`String`): How the dimension value will be formatted. See Formatting.
- Data**Format Spec Over Tolerance** (`String`): Like Data**Format Spec**, but for overtolerances.
- Data**Format Spec Under Tolerance** (`String`): Like Data**Format Spec**, but for undertolerances.
- Data**Arbitrary** (`Bool`): Whether the dimension is replaced by the content of the **Format Spec** field.

:
: `false` - the content of the **Format Spec** is used to format the actual dimensional value.
: `true` - the content of the **Format Spec** will be displayed as text instead of the dimension value.

- Data**Arbitrary Tolerances** (`Bool`): Like Data**Arbitrary**, but for the tolerance.

Override

- Data**Angle Override** (`Bool`): Whether the direction of dimension and extension lines is overridden.

:
: `false` - the directions are computed as usual.
: `true` - the directions are overridden by LineAngle and ExtensionAngle property values.

- Data**Line Angle** (`Angle`): Angle of dimension line with view X-axis (in degrees).
- Data**Extension Angle** (`Angle`): Angle of extension line(s) with view X-axis (in degrees).

References

- Data (Hidden)**Saved Geometry** (`TopoShapeList`): Reference geometry. introduced in 0.21

### View

Base

- View**Keep Label** (`Bool`): Not used.
- View**Stack Order** (`Integer`): Over or underlap relative to other drawing objects. introduced in 0.21

Dimension Format

- View**Arrowsize** (`Length`): The size of the dimension arrows. introduced in 0.21
- View**Color** (`Color`): Color for lines and text.
- View**Flip Arrowheads** (`Bool`): By default the value *inside* the dimension line/arc means the arrows pointing *outwards*. If placed *outside* the dimension line/arc, the arrows point *inwards* the dimension line/arc.

:
: `false` - Let the direction of arrows to be selected automatically according to the rule above.
: `true` - Override the automatically chosen direction and force the opposite one.

- View**Font** (`Font`): The name of the font to use for the dimension text.
- View**Fontsize** (`Length`): Dimension text size.
- View**Gap Factor ASME** (`Float`): Adjusts the gap between the dimension points and the start of the extension lines. The gap is this value times the line width. introduced in 0.21
- View**Gap Factor ISO** (`Float`): Adjusts the gap between the dimension points and the start of the extension lines. The gap is this value times the line width. introduced in 0.21
- View**Line Spacing Factor** (`Float`): Adjusts the gap between the dimension text and the dimension line. The gap is this value times the line width. introduced in 0.21
- View**Line Width** (`Length`): Dimension line weight.
- View**Rendering Extent** (`Enumeration`): Rather universal property specifying how much space the dimension drawing may take up:

:
: `None` - no lines or arrows are drawn, only the bare dimension value is displayed.
: `Minimal` - for lengths and angles a single headed line connecting the dimensional value and the end point's *virtual extension line* is drawn. The extension line itself is not added.
: Diameters are rendered following `Confined` extent, radii following `Reduced` extent.
: `Confined` - for lengths and angles a double headed line (or arc) connecting the start and end point's *virtual extension lines* is drawn, though the extension lines themselves are not added.
: Diameters are drawn with a minimal single headed line from dimensional value to the closest point on circle, radii as with `Reduced` extent.
: `Reduced` - for lengths and angles a single headed line connecting the dimensional value and the end point's *extension line* is drawn along with the extension line itself.
: Diameters are drawn with a single headed line from the center to the closest point on circle, radii with a minimal single headed line from dimensional value to the closest arc point.
: `Normal` - the default value. For lengths and angles a double headed line (or arc) connecting the start and end point's *extension lines* is drawn, the extension lines themselves as well.
: Diameters are drawn as double headed lines striking the center and connecting the closest and farthest points on the circle.
: Radii are drawn as a single headed line from center to the closest arc point.
: `Expanded` - Only diameters support this value, rendering them in a horizontal or vertical length-like way. Other dimension types are rendered as with `Normal` extent.

- View**Standard And Style** (`Enumeration`): Specifies the standard (and its style) according to which the dimension is drawn:

:
:
: `ISO Oriented` - drawn according to the standard ISO 129-1, text is rotated to be parallel with the dimension line tangent.
: `ISO Referencing` - drawn in compliance with ISO 129-1, text is always horizontal, above the shortest possible reference line.
: `ASME Inlined` - drawn according to the standard ASME Y14.5M, text is horizontal, inserted in a break within the dimension line or arc.
: `ASME Referencing` - drawn in compliance with ASME Y14.5M, text is horizontal, short reference line is attached to one side's vertical center.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

The Length Dimension tool can be used in macros and from the Python Console by using the following functions:

```
dim1 = FreeCAD.ActiveDocument.addObject("TechDraw::DrawViewDimension", "Dimension")
dim1.Type = "Distance"
dim1.References2D=[(view1, "Edge1")]
page.addView(dim1)

```

Dimension HorizontalDimension TechDraw TechDraw

- **Page:** New Page, New Page From Template, Update Template Fields, Redraw Page, Print All Pages, Export Page as SVG, Export Page as DXF

---

- **TechDraw Views:** New View, Broken View, Section View, Complex Section View, Detail View, Projection Group, Clip Group, Insert SVG, Bitmap Image, Share View, Project Shape

---

- **Views From Other Workbenches:** Active View, Draft View, BIM View, Spreadsheet View

---

- **Dimensions:** Dimension, Length Dimension, Horizontal Length Dimension, Vertical Length Dimension, Radius Dimension, Diameter Dimension, Angle Dimension, Angle Dimension From 3 Points, Area Annotation, Horizontal Extent Dimension, Vertical Extent Dimension, Repair Dimension References

---

- **Hatching:** Image Hatch, Geometric Hatch

---

- **Symbols:** Weld Symbol, Surface Finish Symbol, Hole/Shaft Fit

---

- **Stacking:** Stack Top, Stack Bottom, Stack Up, Stack Down

- **Aligning:** Align Vertices/Edge Vertically, Align Vertices/Edge Horizontally

---

- **Attributes/Modifications:** Select Line Attributes, Cascade Spacing and Delta Distance, Change Line Attributes, Extend Line, Shorten Line, Toggle View Lock, Position Section View, Align Horizontal Chain Dimensions, Align Vertical Chain Dimensions, Align Oblique Chain Dimensions, Cascade Horizontal Dimensions, Cascade Vertical Dimensions, Cascade Oblique Dimensions, Area Annotation, Arc Length Annotation, Customize Format Label

- **Centerlines/Threading:** Circle Centerlines, Bolt Circle Centerlines, Cosmetic Thread Hole Side View, Cosmetic Thread Hole Bottom View, Cosmetic Thread Bolt Side View, Cosmetic Thread Bolt Bottom View, Cosmetic Intersection Vertices, Offset Vertex, Cosmetic 1 Point Circle, Cosmetic 2 Point Circle, Cosmetic 3 Point Circle, Cosmetic Arc, Cosmetic Parallel Line, Cosmetic Perpendicular Line

- **Format/Organize Dimensions** Horizontal Chain Dimension, Vertical Chain Dimension, Oblique Chain Dimension, Horizontal Coordinate Dimension, Vertical Coordinate Dimension, Oblique Coordinate Dimension, Horizontal Chamfer Dimension, Vertical Chamfer Dimension, Arc Length Dimension, Insert '⌀' Prefix, Insert '□' Prefix, Insert 'n×' Prefix, Remove Prefix, Increase Decimal Places, Decrease Decimal Places

---

- **Annotations:** Text Annotation, Rich Text Annotation, Balloon Annotation, Axonometric Length Dimension

- **Add Lines:** Leader Line, Centerline on Face, Centerline Between 2 Lines, Centerline Between 2 Points, Cosmetic Line Through 2 points, Edit Line Appearance, Toggle Edge Visibility

- **Add Vertices:** Cosmetic Vertex, Midpoint Vertices, Quadrant Vertices

---

- **Miscellaneous:** Remove Cosmetic Object

---

- **Additional:** Line Groups, Templates, Hatching, Geometric dimensioning and tolerancing, Preferences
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
