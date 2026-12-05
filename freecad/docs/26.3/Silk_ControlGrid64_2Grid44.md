# Silk ControlGrid64 2Grid44
<!-- source: https://wiki.freecad.org/Silk_ControlGrid64_2Grid44 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicSurface_64 ControlGrid64_3_1Grid44 Silk

| Silk ControlGrid64_2Grid44 |
| Menu location |
|---|
| Silk → ControlGrid64_2Grid44 |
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

The **Silk ControlGrid64_2Grid44** command creates a 6x4 blended edge grid, a ControlGrid64 object, from two ControlGrid44 objects that share an edge. It is intended to blend two edge grids of connected primary surfaces such as stripe grids, or segment grids .

A blend grid joining two ControlGrid44 edge segments

Two edge grids and the remaining segments derived from two adjacent surfaces → Resulting 6x4 blended edge grid between the surface segments

## Usage

1. Select two ControlGrid44 objects, preferably two stripe grids or segment grids, that share an edge.
2. There are several ways to invoke the command.

  - Press the  ControlGrid64_2Grid44 button.
  - Select the **Silk →  ControlGrid64_2Grid44** option from the menu.

3. A blended edge grid, a **ControlGrid64_2Grid44** object, is created.

## Notes

- A 6x4 blended edge grid is used to create a blended edge surface that blends the edge stripes or edge segments of two segmented surfaces.

## Properties

See also: Property View.

A blended edge grid, a **ControlGrid64_2Grid44** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

C1 - Inputs

- Data**Grid_0** (`Link`): First reference 4X4 grid.
- Data**Grid_1** (`Link`): Second reference 4X4 grid.
- Data**autoG3** (`Bool`): Default is `False`. Activates G3 continuity.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.
- Data**scale_inner_0** (`FloatList`): Default is `[2.0, 2.0, 2.0, 2.0]`. First side inner scale.
- Data**scale_inner_1** (`FloatList`): Default is `[2.0, 2.0, 2.0, 2.0]`. Second side inner scale.
- Data**scale_tangent_0** (`Float`): Default is `2.0`. First grid tangent scale.
- Data**scale_tangent_1** (`Float`): Default is `2.0`. Second grid tangent scale.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the shared edge.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `ControlGrid64_2Grid44`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

CubicSurface_64 ControlGrid64_3_1Grid44 Silk
