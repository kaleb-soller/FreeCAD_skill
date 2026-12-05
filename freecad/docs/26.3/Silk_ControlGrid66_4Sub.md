# Silk ControlGrid66 4Sub
<!-- source: https://wiki.freecad.org/Silk_ControlGrid66_4Sub | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. SubGrid33_2Grid64 SubGrid63_2Surf64 Silk

| Silk ControlGrid66_4Sub |
| Menu location |
|---|
| Silk → ControlGrid66_4Sub |
| Workbenches |
|---|
| Silk |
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

The **Silk ControlGrid66_4Sub** command creates a blended corner grid, a ControlGrid66_4Sub object from 4 corner sub-grids to close a gap surrounded by 4 blended edge grids.

Four SubGrid33 partial grids around a four-sided corner hole, before joining

The finished ControlGrid66_4Sub filling the corner hole

4 selected corner sub-grids → Resulting blended corner grid filling the corner gap

## Usage

1. Select 4 related corner sub-grids in a loop.
2. There are several ways to invoke the command.

  - Press the  ControlGrid66_4Sub button.
  - Select the **Silk →  ControlGrid66_4Sub** option from the menu.

3. A **ControlGrid66_4Sub** object, is created.

## Notes

- Fills four-sided holes between blends (only four-sided holes). Produces a fairly high-quality final surface; other tools handle 3-, 5-, 6-, 7-sided (etc.) holes, but with lower-quality results.
- When blending surfaces across perpendicular edges, a gap/hole appears at the corner, because both blends must be "set back" so they don't overlap. This object joins the SubGrid33 partial grids that extend both input ControlGrid64 objects "into" the gap, creating a single grid. The surface made from this grid (using CubicSurface_66) then bridges across all four blends, giving good continuity with the original surfaces.
- Proven use cases (with reasonably high-quality results):

  - Four surfaces sharing a single corner, with edges matched between them in pairs (a 2×2 "square" setup of 4 surfaces). Segment and set back the shared edges, blend them, build corner SubGrids, and join them with this tool to fill the hole where the shared corner was — the result is a smooth transition across the four original faces.
  - Three surfaces meeting to form a hard corner (like a cube corner). This requires more sectioning of the original surfaces: the result is 2 small blends and one larger blend. Use ControlGrid64_3_1Grid44 opposite the large blend to create a fourth blend, giving 4 blends across the 3 surfaces, from which the 4 SubGrids can be made. The resulting grid/surface produces a "rolling fillet" corner between the two small blends and the large blend.

## Properties

See also: Property View.

A blended corner grid, a **ControlGrid66_4Sub** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

ControlGrid66_4Sub

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**SubGrid_0** (`Link`): First reference 3X3 sub-grid.
- Data**SubGrid_1** (`Link`): Second reference 3X3 sub-grid.
- Data**SubGrid_2** (`Link`): Third reference 3X3 sub-grid.
- Data**SubGrid_3** (`Link`): Fourth reference 3X3 sub-grid.
- Data**Weights** (`FloatList`): Weights.

SubGrid33_2Grid64 SubGrid63_2Surf64 Silk
