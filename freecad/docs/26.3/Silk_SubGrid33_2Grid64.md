# Silk SubGrid33 2Grid64
<!-- source: https://wiki.freecad.org/Silk_SubGrid33_2Grid64 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid64_Surf44 ControlGrid66_4Sub Silk

| Silk SubGrid33_2Grid64 |
| Menu location |
|---|
| Silk → SubGrid33_2Grid64 |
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

The **Silk SubGrid33_2Grid64** command creates a corner sub-grid, a SubGrid33_2Grid64 object, from two blended edge grids sharing one corner.
: It accepts other 6x4 type grids but its main purpose is to close a gap surrounded by 4 blended edge grids by combining 4 of these sub-grids into one blended corner grid and finally a blended corner surface.

Two ControlGrid64 blend grids meeting at a corner, before the sub-grid

The resulting SubGrid33 partial grid extending into the corner gap

2 selected blended edge grids → Resulting corner sub-grid

## Usage

1. Select two blended edge grids meeting at a corner.
2. There are several ways to invoke the command.

  - Press the  SubGrid33_2Grid64 button.
  - Select the **Silk →  SubGrid33_2Grid64** option from the menu.

3. A corner sub-grid, a **SubGrid33_2Grid64** object, is created.

## Notes

- Intended for the case where the two ControlGrid64 objects are blend grids that have segments of one common surface as inputs. The two blends "extend" the common surface, and this partial grid effectively extends the common surface into the corner gap.
- When blending surfaces across perpendicular edges, a gap/hole appears at the corner, because both blends must be "set back" so they don't overlap each other. This object is a partial grid that extends both input ControlGrid64 objects "into" the gap, beginning the process of filling that gap. After making four of these objects, one for each corner of the hole, use ControlGrid66_4Sub to create the complete grid. The surface made from this grid (using CubicSurface_66) will then bridge across all four blends, giving good continuity with the original surfaces.

## Properties

See also: Property View.

A corner sub-grid, a **SubGrid33_2Grid64** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

C1 - Inputs

- Data**Grid_0** (`Link`): First reference 6X4 grid.
- Data**Grid_1** (`Link`): Second reference 6X4 grid.
- Data**adjust_0** (`Float`): Default is `0.0`. First grid tangent scale.
- Data**adjust_1** (`Float`): Default is `0.0`. Second grid tangent scale.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.
- Data**tolerance** (`Float`): Default is `1e-06`. point-to-point connection tolerance for the shared corner.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `SubGrid33_2Grid64`.The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlGrid64_Surf44 ControlGrid66_4Sub Silk
