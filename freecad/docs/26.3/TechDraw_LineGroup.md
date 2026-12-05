# TechDraw LineGroup
<!-- source: https://wiki.freecad.org/TechDraw_LineGroup | version: 26.3 | category: User_Documentation -->

CosmeticEraser Templates TechDraw

## Description

**TechDraw LineGroups** are used to control the appearance of various types of lines.

## Usage

1. Go to the preferences tab *Annotation*.
2. Select in the field **Line Width Group** a LineGroup. These are the groups defined in the LineGroup definition csv file.

To change the LineGroups definition file

1. Go to the preferences tab *General*.
2. Select in the field **Line Group File** a LineGroup definition file.

## Customizing LineGroups

If you have write permission, you can edit `LineGroup.csv` to add your own LineGroups.

This file is usually in:

```
$INSTALL_DIR/Mod/TechDraw/LineGroup/LineGroup.csv

```

Where `$INSTALL_DIR` is the directory where FreeCAD was installed, for example

```
/usr/share/freecad/Mod/TechDraw/LineGroup/LineGroup.csv

```

You can specify your favorite defaults in the TechDraw Preferences.

## LineGroup File Path

- **Windows**: `C:\Program Files\FreeCAD\data\Mod\TechDraw\LineGroup\`
- **Mac**: `/Applications/FreeCAD.app/Contents/Resources/share/Mod/TechDraw/LineGroup/`
- **Linux**: `/usr/share/freecad/Mod/TechDraw/LineGroup/`

  - **snap package**: `/snap/freecad/current/usr/share/Mod/TechDraw/LineGroup`

Note: A new preference has been added to allow you to use your own personal LineGroup file.

```
;FreeCAD LineGroup Definitions
;Format: *GroupName,thin,graphic,thick,extra
;thin: hidden lines
;graphic: dimensions, centerlines
;thick: visible lines
;extra: not implemented

```

```
*FC 0.25mm,0.13,0.18,0.25,0.50
*FC 0.35mm,0.18,0.25,0.35,0.70
*FC 0.50mm,0.25,0.35,0.50,1.00
*FC 0.70mm,0.35,0.50,0.70,1.40
*FC 1.00mm,0.50,0.70,1.00,2.00
*FC 1.40mm,0.70,1.00,1.40,2.00
*FC 2.00mm,1.00,1.40,2.00,2.00

```

## Note

- Line width in TechDraw is always specified in mm, even when using other unit systems.

CosmeticEraser Templates TechDraw TechDraw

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
