# Silk CubicSurface 64
<!-- source: https://wiki.freecad.org/Silk_CubicSurface_64 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid64 ControlGrid64_2Grid44 Silk

| Silk CubicSurface_64 |
| Menu location |
|---|
| Silk → CubicSurface_64 |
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

The **Silk CubicSurface_64** command creates a 6x4 cubic surface, a CubicSurface_64 object, from a ControlGrid64 object such as a control grid, a blended edge grid, or a ControlGrid64_3_1Grid44.

A CubicSurface_64 blend between two CubicSurface_44 objects

## Usage

1. Select a control grid, a blended edge grid, or a ControlGrid64_3_1Grid44.
2. There are several ways to invoke the command.

  - Press the  CubicSurface_64 button.
  - Select the **Silk →  CubicSurface_64** option from the menu.

3. A 6x4 cubic surface, a **CubicSurface_64** object, is created.

## Notes

- A 6x4 cubic surface is used for mixing four-point and six-point polys/edges, or for blending edges of four-point contours. It can produce blends along the edges of CubicSurface_44 objects. The edges touching the blended objects are four-pointed; the edges reaching from one blended object to the other are six-pointed.
- This is still a cubic grid/surface in both directions, but one direction is now Bézier (4 points) while the other is not (6 points). The price of the extra control points is that this surface is only guaranteed G2 internally along the 6-point direction (it may be G3 under the right setup); it remains Bézier and G3 along the 4-point direction.

## Properties

See also: Property View.

A **CubicSurface_64** is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

C1 - Inputs

- Data**Grid** (`Link`): Control Grid.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `CubicSurface_64`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlGrid64 ControlGrid64_2Grid44 Silk
