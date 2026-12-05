# TechDraw ProjectShape
<!-- source: https://wiki.freecad.org/TechDraw_ProjectShape | version: 26.3 | category: User_Documentation -->

ShareView ActiveView TechDraw

| TechDraw ProjectShape |
| Menu location |
|---|
| TechDraw → TechDraw Views → Project Shape |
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
| Draft Shape2DView |
|  |

## Description

The **TechDraw ProjectShape** tool creates projections of shapes. The projections are created in the 3D View, and not on a TechDraw Page.

## Usage

1. Optionally rotate the 3D View. The objects will be projected onto a plane parallel to the screen i.e. along the 3D View's camera direction, which is used as the default Data**Direction** property.
2. Select one or more objects. For each object a separate projection will be created.
3. Select the **TechDraw → TechDraw Views →  Project Shape** option from the menu.
4. The **Project Shapes** task panel opens. See Properties.
5. Set the desired options.
6. The selected options should not result in an empty projection as this will cause an error. For example, for an object with only sharp edges such as a Part Box, the **Visible sharp edges** and/or **Hidden sharp edges** option must be checked.
7. Press the OK button.
8. The projection is placed on the XY-plane.
9. Optionally change the Data**Placement** property and/or Data**Direction** property of the projection.

## Properties

A Projection object is derived from a Part Feature and inherits all its properties. It also has the following additional properties:

### Data

Projection

- Data**Source** (`Link`): The shape to project.
- Data**Direction** (`Vector`): The direction of the projection. This is the normal vector of the projection plane.
- Data**VCompound** (`Bool`): If `true`, visible sharp edges are shown. Example: all edges of a Part Box.
- Data**Rg1 Line VCompound** (`Bool`): If `true`, visible smooth edges are shown. Example: the edges between a fillet and its adjoining faces.
- Data**Rg NLine VCompound** (`Bool`): If `true`, visible sewn edges are shown. Example: the seam of a 360° cylindrical face.
- Data**Out Line VCompound** (`Bool`): If `true`, visible outline edges (that are not sharp) are shown. Example: the side view of a Part Cylinder has two such edges.
- Data**Iso Line VCompound** (`Bool`): If `true`, visible isoparameters are shown. Does not work currently.
- Data**HCompound** (`Bool`): If `true`, hidden sharp edges are shown.
- Data**Rg1 Line HCompound** (`Bool`): If `true`, hidden smooth edges are shown
- Data**Rg NLine HCompound** (`Bool`): If `true`, hidden sewn edges are shown.
- Data**Out Line HCompound** (`Bool`): If `true`, hidden outline edges are shown.
- Data**Iso Line HCompound** (`Bool`): If `true`, hidden isoparameters are shown. Does not work currently.

ShareView ActiveView TechDraw TechDraw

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
