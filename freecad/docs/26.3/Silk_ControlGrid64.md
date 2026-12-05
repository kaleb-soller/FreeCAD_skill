# Silk ControlGrid64
<!-- source: https://wiki.freecad.org/Silk_ControlGrid64 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicSurface_66 CubicSurface_64 Silk

| Silk ControlGrid64 |
| Menu location |
|---|
| Silk → ControlGrid64 |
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

The **Silk ControlGrid64** command creates a 6x4 control grid, a ControlGrid64 object, from two 4 point control polygons and two 6 point control polygons matching on opposite edges.

A ControlGrid64 mixing 4-point and 6-point edges

## Usage

1. In the 3D View: Select 4 connected edges sequentially in counter-clockwise direction (looking from the outer side).

  1. First 6 point control polygon.
  2. First 4 point control polygon.
  3. Second  6 point control polygon.
  4. Second  4 point control polygon.

2. There are several ways to invoke the command.

  - Press the  ControlGrid64 button.
  - Select the **Silk →  ControlGrid64** option from the menu.

3. A 6x4 control grid, a **ControlGrid64** object, is created.

## Notes

- Used to create mixed-degree contour surfaces.
- Typically, grids of this type (6x4) are created automatically by other tools. Manually creating this type of grid (and its associated surface) directly from polys has limitations, because they cannot (yet) be segmented or blended. They remain compatible with all tools that take a ControlGrid64 as input, even though those tools assume the grids were generated automatically.
- When segmentation becomes available, the grid/surface will be cut into three ControlGrid44 objects at preset locations — an exact conversion with no loss of precision. These three pieces will then be workable through all the tools available for ControlGrid44 and CubicSurface_44 objects.

## Properties

See also: Property View.

A 6x4 control grid, a **ControlGrid64** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

C1 - Inputs

- Data**Poly4_1** (`Link`): Second control polygon.
- Data**Poly4_3** (`Link`): Fourth control polygon.
- Data**Poly6_0** (`Link`): First control polygon.
- Data**Poly6_2** (`Link`): Third control polygon.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 4 corners.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `ControlGrid64_4`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

CubicSurface_66 CubicSurface_64 Silk
