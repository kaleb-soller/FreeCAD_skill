# Silk Workbench
<!-- source: https://wiki.freecad.org/Silk_Workbench | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Silk External Workbench Icon

## Introduction

The **Silk Workbench** is an external workbench that creates NURBS surfaces in FreeCAD. Silk is the new name of the NURBSlib_EVM project, and provides NURBS surface modeling tools focused on low degree and seam continuity.

## Description

A **NURBS** is a smooth curve or surface whose form is controlled by a relatively small number of **control points**, which float close to the curve or surface without lying on it. As their name indicates, control points are what the user manipulates to control the curve or surface. The "refinement" of a NURBS is controlled by its degree, and the "distance of effect" of a control point is controlled by the knot vector of the NURBS.

A complex surface model built entirely with Silk Workbench's NURBS tools

**Low degree:** Silk NURBS curves and surfaces use the minimum degree suitable for the intended goal, and knot vectors are kept to a small, consistent set. With most NURBS modeling problems, the apparent solution is to increase the degree and number of knots — while perfectly valid, this raises both the computational difficulty and the organizational challenge of managing control points. Silk aims to provide tools of the lowest mathematical complexity for each problem it solves.

**Seam continuity:** Silk's goal is to allow complex models to be built from individual NURBS sections — either by creating new surfaces that are continuous with existing ones, or by providing tools to create smooth transitions where surfaces were initially created with discontinuities.

FreeCAD does the heavy lifting:

- Providing a planar sketch interface that can be located anywhere in 3D space, to manipulate simple groups of very few control points (Silk can use multiple sketches in different planes to construct truly 3D curves and surface edges).
- Drawing the smooth surfaces once the appropriate control grids have been prepared using Silk tools.

Silk Workbench merely provides methods for combining these simple sketches into control point grids, which FreeCAD then converts into NURBS surfaces.

A single continuous surface folded like a handkerchief, demonstrating seam continuity across a fold

Four base surfaces blended across a shared corner using Silk Workbench's N-star blending tools

## Limitations

Although Silk Workbench is intended to provide efficient and user-friendly tools in the long term, at this time it behaves more like a low-level library with GUI access to its functions. Individual functions create individual document objects, and in the future, relevant functions might be chained together automatically to create complex nested objects. The current objects are very likely to persist, both as individual document objects and as sub-objects in the future.

Modeling can be done in the current state, and the resulting data structures are efficient, but the process can be laborious. The best path forward for user-friendliness will depend heavily on the outcome of several debates within the FreeCAD community on how parts, solid bodies, assemblies, and object linking are organized.

In the meantime, Silk does offer a few tools not otherwise available in FreeCAD (e.g. 3D splines), and can in general be seen as a sandbox for surface design, control strategies, data structures, and algorithms.

## Tools

### Sketches

Sketches are the fundamental control elements of Silk curves and eventually Silk surfaces, see Sketcher workbench for information about sketch tools and their general usage. Keep in mind to use the New Sketch command of the Sketcher workbench to create sketches, not its PartDesign counterpart.

### Silk Tools

The Silk tools are all located in the Silk menu and the Silk Commands toolbar that appear when you load the Silk Workbench.

- ControlPoly4: Creates a 4 point control polygon from a variety of inputs.
- CubicCurve_4: Creates a Bézier cubic curve from a ControlPoly4.
- Point_onCurve: Creates a point on a CubicCurve_4 or CubicCurve_6 (also works on some curves outside of Silk).
- ControlPoly4_segment: Creates a 4 point segment polygon for a segment of a CubicCurve_4, between two points on the curve.
- ControlGrid44: Creates a 4x4 control grid from four connected ControlPoly4 edges.
- ControlGrid44_Rotate: Creates a 4x4 rotate grid from three ControlPoly4 edges.
- ControlGrid44_flow: Creates a 4x4 flow grid from a ControlGrid44.
- CubicSurface_44: Creates a cubic surface from a ControlGrid44.
- ControlGrid44_EdgeSegment: Creates a stripe grid from a CubicSurface_44 and one CubicCurve_4 segment.
- ControlGrid44_2EdgeSegments: Creates a segment grid from a CubicSurface_44 and two CubicCurve_4 segments.
- ControlPoly6: Creates a 6 point control polygon from various inputs.
- CubicCurve_6: Creates a cubic NURBS curve from a ControlPoly6.
- ControlGrid66: Creates a ControlGrid66 from four connected ControlPoly6 edges.
- CubicSurface_66: Creates a CubicSurface_66 from a ControlGrid66.
- ControlGrid64: Creates a ControlGrid64 from two ControlPoly4 and two ControlPoly6 objects matching on opposite edges.
- CubicSurface_64: Creates a 6x4 cubic surface from a ControlGrid64 of any type.
- ControlGrid64_2Grid44: Creates a 6x4 blended edge grid from two ControlGrid44 objects that share a corner.
- ControlGrid64_3_1Grid44: Creates a 6x4 corner fillet grid from a ControlGrid44 selected by one of its corner vertices.
- ControlGrid64_normal:
- ControlGrid64_Surf44: Creates a ControlGrid64_Surf44 from a CubicSurface_44.
- SubGrid33_2Grid64: Creates a corner sub grid.
- ControlGrid66_4Sub: Creates a blended corner grid.
- SubGrid63_2Surf64: Creates a multi corner sub-grid from two CubicSurface_64 surfaces.
- ControlGridNStar66: Creates a blended multi corner grid from three or more SubGrid63_2Surf64 objects.
- CubicNStarSurface_NStar66: Creates a blended multi corner surface from a ControlGridNStar66.
- StarTrim_CubicNStar: Creates a blended corner collar from a CubicNStarSurface_NStar66 object.
- SilkPose: Creates a SilkPose object, a support with a 3D placement calculated from linked references, intended to attach sketches.
- Reload_Silk: Reloads the Silk workbench (specifically, just its core library) without exiting FreeCAD, after making code changes.

## Workflow

The individual tool of the Silk workbench on their own are quite easy to use and only require a brief description. The hard part is to organize the model tree in a way to be able to handle the huge amount of simple objects instead of losing control. See the author's video tutorials published on the forum (find the link in the References)

### Basic Workflow

1. The idea is to start with modeling a structure of simple support surfaces, the primary surfaces, and their edge curves, the primary curves as a first step.
2. Now each primary curve is "split" into 3 curve segments, two corner segments and one middle segment in between. These are used to "split" 5 segments from the primary surface, one in the center, the portion of the primary surface, the center surface (restored surface in the tutorial), that is kept, and four **edge grids to blend**.
3. Pairs of adjacent edge grids to blend are combined into a blended edge grid and finally a blended edge surface.
4. Finally the gaps surrounded by the blended grids and surfaces are filled with corner blend grids and finally corner blend surfaces

#### Primary Surfaces

Primary surfaces are 4x4 surfaces that create the raw shape before blending.

1. Create one control sketch for each curved edge of the primary surface.
2. Create a control polygon from each sketch, and a few more between pairs of corner vertices for straight edges.
3. Create control grids from loops of 3 or 4 control polygons.

  - If necessary create smoother Silk ControlGrid44_flow grids.

4. Create primary surfaces from the grids.

Sketches → Control polygons for curved edges → Control polygon for straight edges added → 4x4 control Grids → Flow variant control grids → Primary 4x4 surfaces

#### Primary Curves

Primary curves are cubic curves representing the edge curves of the primary surfaces. They are created from the same control polygons as the control grids of the surface.

1. Create one primary curve from each control polygon.

Control polygons → Primary curves → Primary curves and surfaces

#### Curve Segments

3 curve segments, determined by 4 points, are placed on the primary curves. Since splitting curves is not (yet) implemented, new segment polygons and curve segments that match exactly with their underlying primary curve are created between each pair of points. The **middle segment** controls the area of the primary surface along the curve that will not change. (For clarity, a different color is applied on the outer **corner segments**)

1. Create 4 points on a primary curve, one start point, one end point, and two cut points in between.
2. Create 3 segment polygons:

  1. One between the start point and its neighboring cut point.
  2. One between both cut points.
  3. One between its neighboring cut point and the end point.

3. Create one curve segment from each segment polygon (and apply a different color on the corner segments).

Primary curves and surfaces → Points on curves added → Segment polygons replaced primary curves → Curve segments replaced segment polygons → Primary surfaces and curve segments

#### Sub-Surfaces

As curves, surfaces cannot be split, instead matching 4x4 grids and 4x4 sub-surfaces are added on a support surface.

##### Center Surfaces

In this case the center grid (grid to restore) and the center surface (restored surface), representing the area to be kept, are obtained from a primary surface in connection with 2 middle segments on two adjacent edges of the surface.

1. Create a 4x4 center grid from:

  1. One primary surface.
  2. One of its related middle segments.
  3. Another of its related middle segments on an adjacent edge.

2. Create a 4x4 center surface from the center grid

1 primary surface and 2 middle segments selected → Center grid on its support surface → Center surface on its support surface → One center surface on each support surface

##### Edge Grids

Related edge grids are obtained from the same surface in connection with 1 inner and 1 outer corner curve segment on two adjacent edges of the surface.

1. Create a 4x4 edge grid from:

  1. One primary surface.
  2. One of its related middle segments.
  3. One of its related corner segments on an adjacent edge.

1 primary surface, 1 middle segment, and 1 corner segment selected → Edge grid on its support surface → All 4 possible edge grids on each support surface

##### Recent Alternative

It is now also possible to create the center grid and all 4 edge grids in one operation using the same tool:

1. Create a 4x4 edge grid from:

  1. One primary surface.
  2. All 3 of its related curve segments on one edge.
  3. All 3 of its related curve segments on an adjacent edge.

1 primary surface and 2x 3 curve segments selected → 1 center grid and 4 edge grids on their support surface → 1 center grid and 4 edge grids on each support surface → 1 center surface and all 4 surrounding edge grids on each support surface

#### Blended Edge Surfaces

Two adjacent 4x4 edge grids can be combined into a 6x4 blended edge grid which is used to create a 6x4 blended edge surface:

1. Create a 6x4 blended edge grid from 2 adjacent edge grids.
2. Create a blended edge surface from the blended edge grid.

Center surfaces and surrounding edge grids → Center surfaces and a pair of adjacent edge grids → 1 blended edge grid replaced both edge grids → Center surfaces with all 12 possible blended edge grids → Center surfaces with blended edge surfaces from the blended edge grids, and the remaining edge grids

#### Corner Blend Surfaces

The workflow to create a corner blend surface depends on the number of blended edge surfaces surrounding the corner gap; 4 in this example.

##### Corner Blend Between 4 Blended Edges

Two 6x4 blended edge grids meeting at a single point are used to create a 3x3 corner sub-grid, and 4 corner sub-grids are combined into one 6x6 blended corner grid that is used to create a 6x6 blended corner surface:

1. Create 4 corner sub-grids from 2 blended edge grids each, belonging to the same primary surface.
2. Create a blended corner grid from 4 corner sub-grids surrounding the same gap.
3. Create a blended corner surface from the blended corner grid.

Center surfaces and blended edge grids → Center surfaces and 2 blended edge grids → 1 corner sub-grid added → 4 corner sub-grids belonging to the same gap → 1 blended corner grid replaced the 4 corner sub-grids

Center surfaces with blended edge grids, and all 4 yet possible blended corner grids → Blended corner surfaces replaced the blended corner grids → Center surfaces with blended edge and corner surfaces, and the remaining edge grids

##### Corner Blend Between 3, 5, or 6 Blended Edges

Two 6x4 blended edge grids sharing a point are used to create a 6x3 corner sub-grid, and 3, (4), 5, or 6 corner sub-grids are combined into one N6 blended corner grid that is used to create a 6x6 blended corner surface:

1. Create 3 to 6 6x3 corner sub-grids from 2 blended edge surfaces each.
2. Create an N6 blended corner grid from 3 to 6 corner sub-grids surrounding the same gap.
3. Create a blended corner surface from the blended corner grid.

Center surfaces with blended edge surfaces → 1 corner sub-grid added → All 6 corner sub-grids added → 1 N6 blended corner grid added → Center surfaces with blended edge surfaces and 1 N6 blended corner surface that replaced the grids

### Handling Curves

In contrast to other applications Silk surfaces seem to be derived from polygons instead of curves, but their edge curves are calculated in the background. To make them visible as separate objects Silk provides 2 tools:

- The CubicCurve_4 tool creates a cubic curve from a 4 node control polygon, and it is used for primary curves and curve segments.
- The CubicCurve_6 tool creates a cubic curve from a 6 node polygon.

#### Curve Set

Each primary surface supports nine surface segments and curve segments control the layout. To extend a patchwork of primary surfaces it is recommended to use prepared groups of control sketch, primary polygon, primary curve, points on curve, segment polygons, and segment curves.

1. Create a control polygon from a 3L sketch (4 points, 3 links).
2. Create a primary curve from the control polygon.
3. Create 4 points on the primary curve, a start point, an end point, and 2 cut points.
4. Create one segment polygon between each pair of neighboring points on the primary curve.
5. Create one curve segment from each segment polygon.
6. Create a  group, label it e.g. **Curve_3Seg_3L_000**, and insert all previously created elements, including the sketch

3L Sketch in edit mode → 3L Sketch in normal mode → Control polygon → Control polygon and primary curve added

Primary curve → 4 points on curve added → Color coded points with u parameters adjusted → Segment polygons replaced the primary curve → The resulting curve set with color coded curve segments from the segment polygons

For clarity, the outer curve segments as well as start and end point are colored differently, and only curve segments and points of the curve set are kept visible. (The colors are according to those used in the author's video series)

#### Layout Set

The sketch of a curve set can be attached to a layout sketch with zero offset, project the relevant geometry segment as external geometry, and constrain start and end point of the polyline to its vertices. This way several control sketches can be concatenated on the plane of this layout sketch. Several copies of a main Layout sketch can be attache to it with certain offsets to supply a set of longitudinal cross-sections for e.g. a boat hull. These sections can be connected by some more curve sets and thus creating a frame of primary curves for a patchwork of primary surfaces.

1. Attach one curve set to each link of the layout sketch.

  1. In the Property View of a curve set sketch:

    1. Assign the layout sketch to the Data**Attachment Support** property.
    2. Set the Data**Map Mode** property to `ObjectXY`.

  2. In a sketch of a curve set in edit mode:

    1. Project the related link of the layout sketch.
    2. Constrain the start and end points of external projected line and sketch geometry coincident.

Layout sketch → 4 curve sets placed along the layout sketch

#### Blend Curves

A blend curve creates a smooth transition from one middle curve segment of one curve set to the other middle curve segment of another curve set, based on the adjacent corner curve segments. The one genuinely valuable use case, in the context of the official workflow, is studying a set of Bézier elements and their blends in 2D before building the surfaces in 3D.

1. Create a blend polygon from 2 adjacent corner curve segments.
2. Create a blend curve from the blend polygon.

2 curve sets → 2 adjacent curve segments → Blend polygon → Blend curve

## Object Types

The Silk workbench relies on sketches and provides tools to create 4 types of objects:

- Polygons
- Curves
- Grids
- Surfaces

And also tools for helper objects:

- Point_onCurve: Required to create curve segments.
- SilkPose: An attachment support for the Silk environment.

### Sketches

Silk uses 4 special types of sketches to create control polygons:

- 4 point wire sketch: Contains 4 points connected by 3 straight lines exactly.
- 6 point wire sketch: Contains 6 points connected by 5 straight lines exactly.
- Node sketch: Contains 1 circle and 1 line starting at its center.
- Extended node sketch: Contains 1 circle and 2 lines, the first starts at the circle center, and the second at the first line's endpoint.

Any other sketch is accepted but only the first detected arc will be taken into account, or the first straight line if there is no arc in the sketch.

### Polygons

Silk uses two types of polygons to control NURBS curves and surfaces.

- 4 point polygons
- 6 point polygons

#### 4 point polygons

4 point polygons, the ControlPoly4 objects, are created with the ControlPoly4 tool and come in several sub-types depending on the selected input element.

Another 4 point polygon is created with the ControlPoly4_segment tool. The ControlPoly4_segment object, is used to extract a segment of a NURBS curve.

#### 6 point polygons

6 point polygons, the ControlPoly6 objects, are created with the ControlPoly6 tool and come in several sub-types depending on the selected input element.

### Curves

Silk uses two types of NURBS curves:

- Cubic curves controlled by a 4 point polygon, these are created with the Silk_CubicCurve_4 tool.
- Cubic curves controlled by a 6 point polygon, these are created with the Silk_CubicCurve_6 tool.

### Grids

Silk uses several types of grids to span a NURBS surface:

- 4x4 grids
- 6x4 grids
- 6x6 grids

#### 4x4 Grids

- 4 sided grid created with the ControlGrid44 tool.
- 3 sided grid created with the ControlGrid44_Rotate tool.
- 4 sided grid created with the ControlGrid44_flow tool.
- 4 sided grid created with the ControlGrid44 tool.
- 4 sided grid created with the ControlGrid44_2EdgeSegments tool.

#### 6x4 Grids

- 4 sided grid created with the ControlGrid64 tool.
- 4 sided grid created with the ControlGrid64_2Grid44 tool.
- 3 sided grid created with the ControlGrid64_3_1Grid44 tool.
- 4 sided grid created with the ControlGrid64_Surf44 tool.

#### 6x6 Grids

- 4 sided grid created with the ControlGrid66 tool.

### Surfaces

Silk creates several types of NURBS surfaces.

- 4x4 surfaces controlled by a 4x4 grid, these are created with the CubicSurface_44 tool.
- 6x4 surfaces controlled by a 6x4 grid, these are created with the CubicSurface_64 tool.
- 6x6 surfaces controlled by a 6x6 grid, these are created with the CubicSurface_66 tool.

## Installation

Recommended install is via the Addon Manager found under the **Tools → Addon Manager** menu.

## References

- Author: @edwardvmills
- Source: https://github.com/edwardvmills/Silk
- Docs: http://edwardvmills.github.io/NURBSlib_EVM/ & https://github.com/edwardvmills/Silk/wiki
- Thread: https://forum.freecad.org/viewtopic.php?t=23243
- Tutorials: https://forum.freecad.org/viewtopic.php?t=105093 - A series of videos linked to the forum.
- Issues: https://github.com/edwardvmills/Silk/issues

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
