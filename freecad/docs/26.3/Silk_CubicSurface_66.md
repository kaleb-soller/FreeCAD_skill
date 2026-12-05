# Silk CubicSurface 66
<!-- source: https://wiki.freecad.org/Silk_CubicSurface_66 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid66 ControlGrid64 Silk

| Silk CubicSurface_66 |
| Menu location |
|---|
| Silk → CubicSurface_66 |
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

The **Silk CubicSurface_66** command creates a 6x6 cubic surface, a CubicSurface_66 object, from a 6x6 control grid.

A CubicSurface_66 surface

6x6 control grid → Resulting 6x6 cubic surface

## Usage

1. Select a 6x6 control grid
2. There are several ways to invoke the command.

  - Press the  CubicSurface_66 button.
  - Select the **Silk →  CubicSurface_66** option from the menu.

3. A 6x6 cubic surface, a **CubicSurface_66** object, is created.

## Notes

- Mainly intended to be applied to automatically generated grids. Can also be used manually for hard-edge surfacing, manually aligned for tangency, or even manually aligned for G2 (very difficult and limited).
- 6-point edges cannot (yet) be blended with Silk tools.
- This is still a cubic surface (degree 3), but no longer Bézier, so additional control points are allowed. The price of these extra control points is that this surface is only guaranteed G2 internally (it may be G3 under the right setup).
- When segmentation becomes available, the grid/surface will be cut into nine ControlGrid44 objects at preset locations — an exact conversion with no loss of precision. These nine pieces will then be workable through all the tools available for ControlGrid44 and CubicSurface_44 objects.

## Properties

See also: Property View.

A 6x6 cubic surface, a **CubicSurface_66** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

C1 - Inputs

- Data**Grid** (`Link`): Control Grid.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `CubicSurface_66`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlGrid66 ControlGrid64 Silk
