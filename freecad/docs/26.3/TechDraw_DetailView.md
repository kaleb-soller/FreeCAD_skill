# TechDraw DetailView
<!-- source: https://wiki.freecad.org/TechDraw_DetailView | version: 26.3 | category: User_Documentation -->

ComplexSection ProjectionGroup TechDraw

| TechDraw DetailView |
| Menu location |
|---|
| TechDraw → TechDraw Views → Detail View |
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
| TechDraw View |
|  |

## Description

The **TechDraw DetailView** tool creates a view of a small area of an existing view.

Detail view with a circular outline

## Usage

1. Select a base view for the detail view.
2. There are several ways to invoke the tool:

  - Press the Detail View button.
  - Select the **TechDraw → TechDraw Views →  Detail View** option from the menu.

3. A highlight outline is added to the base view, a detail view is added to the page, and a task panel opens.
4. For clarity it is best to move the detail view so that it no longer overlaps the base view: hold down the left mouse button on its frame or label and drag it to a new position.
5. To change the position of the highlight outline do one of the following:

  - Move the outline by dragging:

    1. Press the Drag Highlight button.
    2. The outline is marked on the page and a temporary *drag* label is added.
    3. Hold down the left mouse button on the outline itself, or on that label, and drag the outline to a new position.

  - Move the outline by coordinate input:

    1. Change the X- and Y-coordinates in the task panel. The coordinates are relative to the center of the base view.

6. Optionally change the **Radius** of the detail view.
7. Optionally change the **Scale type** and **Scale factor** of the detail view. See TechDraw View for more information.
8. Specify a **Reference**. This label will be displayed near the highlight outline.
9. Press the OK button.

## Notes

- To edit a detail view double-click it in the Tree View.
- The outlines of detail views can be round or square. This is controlled by the **Detail view outline shape** preference.
- Forum topic with a good discussion about setting the anchor.

## Properties

See also: Property View.

In the properties of the Data**Base View** you can change the appearance of the detail outline.

A Detail View, formally a `TechDraw::DrawViewDetail` object, is derived from a Part View, formally a `TechDraw::DrawViewPart` object, and inherits all its properties. It also has the following additional properties:

### Data

Appearance

- Data**Show Matting** (`Bool`): Show or hide the matting around the detail view. introduced in 1.0
- Data**Show Highlight** (`Bool`): Show or hide the detail highlight in the source view. introduced in 1.0

Detail

- Data**Base View** (`Link`): The view on which the detail view is based.
- Data**Anchor Point** (`Vector`): The center of the detail view within the Data**Base View**.
- Data**Radius** (`Float`): The size of the area in the Data**Base View** that is displayed in the detail view.
- Data**Reference** (`String`): An identifier for the detail view in the Data**Base View**.

ComplexSection ProjectionGroup TechDraw TechDraw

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
