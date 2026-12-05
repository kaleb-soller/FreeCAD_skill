# TechDraw SpreadsheetView
<!-- source: https://wiki.freecad.org/TechDraw_SpreadsheetView | version: 26.3 | category: User_Documentation -->

ArchView Dimension TechDraw

| TechDraw SpreadsheetView |
| Menu location |
|---|
| TechDraw → Views From Other Workbenches → Spreadsheet View |
| Workbenches |
|---|
| TechDraw, Spreadsheet |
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

The **TechDraw SpreadsheetView** tool allows you to place a view of a selected spreadsheet on a TechDraw page.

introduced in 1.0: The TechDraw View tool can also create a Spreadsheet View.

Spreadsheet element inserted in the TechDraw drawing page

## Usage

1. Select a spreadsheet in the Tree View.
2. If there are multiple drawing pages in the document: optionally add the desired page to the selection by selecting it in the Tree View.
3. Select the **TechDraw → Views From Other Workbenches →  Spreadsheet View** option from the menu.
4. If there are multiple drawing pages in the document, and if no page is displayed in the Main View Area and you have not yet selected a page, the **Page Chooser** dialog box opens:

  1. Select the desired page.
  2. Press the OK button.

5. A Spreadsheet View is inserted.
6. Adjust the cell range of the view by changing its Data**Cell Start** and Data**Cell End** properties.

## Properties

See also: Property View.

A Spreadsheet View, formally a `TechDraw::DrawViewSpreadsheet` object, has the properties that are common to all View types. It also has the following additional properties:

### Data

Drawing view

- Data (Hidden)**Symbol** (`String`): The SVG code defining this symbol.
- Data (Hidden)**Editable Texts** (`StringList`): Substitution values for the editable strings in this symbol. Not used.
- Data**Owner** (`Link`): Feature to which this symbol is attached. introduced in 1.0

Spreadsheet

- Data**Source** (`Link`): The spreadsheet to be added to the page.
- Data**Cell Start** (`String`): The top left cell of the cell range to be included in this view.
- Data**Cell End** (`String`): The bottom right cell of the cell range to be included in this view.
- Data**Font** (`Font`): The name of the font used for texts.
- Data**Text Color** (`Color`): The color of texts and lines that have no color specified in the spreadsheet.
- Data**Text Size** (`Float`): The font size of texts.
- Data**Line Width** (`Float`): The width of the cell borders.

ArchView Dimension TechDraw TechDraw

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
