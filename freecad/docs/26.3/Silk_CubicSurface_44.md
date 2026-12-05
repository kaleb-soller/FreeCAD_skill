# Silk CubicSurface 44
<!-- source: https://wiki.freecad.org/Silk_CubicSurface_44 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid44_flow ControlGrid44_EdgeSegment Silk

| Silk CubicSurface_44 |
| Menu location |
|---|
| Silk → CubicSurface_44 |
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

The **Silk CubicSurface_44** command creates a 4x4 cubic surface, a CubicSurface_44 object, from a control grid, a rotate grid, a flow grid, a stripe grid, or a segment grid.

A CubicSurface_44 built from a ControlGrid44

control grid (ControlGrid44_4) → Resulting cubic surface

Rotate grid (ControlGrid44_3_Rotate) → Resulting cubic surface

## Usage

1. Select a control grid, a rotate grid, a flow grid a stripe grid, or a segment grid.
2. There are several ways to invoke the command.

  - Press the  CubicSurface_44 button.
  - Select the **Silk →  CubicSurface_44** option from the menu.

3. A 4x4 cubic surface, a **CubicSurface_44** object, is created.

## Notes

- This is a Bezier cubic surface, intended as the basic "building block" surface that complex models are based on. All editing is done by editing its underlying ControlGrid44.
- It can be used for hard-edge surfacing, or manually aligned for tangency (G1). It can also be blended along hard edges with other CubicSurface_44 objects (by way of ControlGrid64 objects), for high continuity (G2).
- This does for the ControlGrid44 object what CubicCurve_4 does for the ControlPoly4. Refer to the description given for the Bézier cubic curve — those comments apply here to the surface rather than just a curve.
- ControlGrid44 objects manually built from polys are almost always intended to be used by surfaces, but many automatically created ControlGrid44 objects are intended to be consumed by blend grids. Because of these different possible paths, grid creation is kept separate from surface creation, so a useful grid is not locked inside a surface and remains accessible to other operations.
- At some point in the future, it is planned to allow clicking a surface where a grid is expected, automatically finding the grid inside the surface, so tools can use either the grid or the surface as needed — this is straightforward but requires a fair amount of programming work. For now, the exact object type needed must be fed directly into each function.

## Properties

See also: Property View.

A cubic surface, a **CubicSurface_44** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

C1 - Inputs

- Data**Grid** (`Link`): Control Grid.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `CubicSurface_44`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlGrid44_flow ControlGrid44_EdgeSegment Silk
