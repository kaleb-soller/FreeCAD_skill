# TechDraw ExtensionCreateObliqueCoordDimension
<!-- source: https://wiki.freecad.org/TechDraw_ExtensionCreateObliqueCoordDimension | version: 26.3 | category: User_Documentation -->

ExtensionCreateVertCoordDimension ExtensionCreateHorizChamferDimension TechDraw

| TechDraw ExtensionCreateObliqueCoordDimension |
| Menu location |
|---|
| TechDraw → Format/Organize Dimensions → Oblique Coordinate Dimension |
| Workbenches |
|---|
| TechDraw |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.20 |
| See also |
|---|
| TechDraw ExtensionCreateHorizCoordDimension, TechDraw ExtensionCreateVertCoordDimension |
|  |

## Description

The **TechDraw ExtensionCreateObliqueCoordDimension** tool creates oblique coordinate dimensions: multiple evenly spaced dimensions starting from the same baseline.

On the right the created dimensions

## Usage

1. Optionally specify the cascade spacing with the TechDraw ExtensionSelectLineAttributes tool.
2. Select three or more vertices.
3. The selection order of the first two vertices determines the position of the baseline. If the vertex that is selected first is to the left of the second, the baseline is created at the leftmost vertex, else it is created at the rightmost vertex.
4. The first two vertices also define the direction.
5. There are several ways to invoke the tool:

  - introduced in 1.0: If the **Dimensioning tools** preference is set to `Single tool` (default): press the down arrow to the right of the  button and select the ** Oblique Coordinate Dimension** option from the dropdown.
  - If this preference has a different value (and in 0.21 and below): press the Oblique Coordinate Dimension button.
  - Select the **TechDraw → Format/Organize Dimensions →  Oblique Coordinate Dimension** option from the menu.

6. Coordinate dimensions with centered dimension texts are created.

ExtensionCreateVertCoordDimension ExtensionCreateHorizChamferDimension TechDraw TechDraw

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
