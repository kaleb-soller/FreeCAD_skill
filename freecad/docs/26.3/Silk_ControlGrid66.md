# Silk ControlGrid66
<!-- source: https://wiki.freecad.org/Silk_ControlGrid66 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicCurve_6 CubicSurface_66 Silk

| Silk ControlGrid66 |
| Menu location |
|---|
| Silk → ControlGrid66 |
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

The **Silk ControlGrid66** command creates a 6x6 control grid, a ControlGrid66 object, from 4 connected 6 point control polygons.

A ControlGrid66 built from four ControlPoly6 edges

Four connected 6 point control polygons → Resulting 6x6 control grid

## Usage

1. In the 3D View: Select 4 connected 6 point control polygons sequentially in counter-clockwise direction (looking from the outer side).
2. There are several ways to invoke the command.

  - Press the  ControlGrid66 button.
  - Select the **Silk →  ControlGrid66** option from the menu.

3. A 6x6 control grid, a **ControlGrid66_4** object, is created.

## Notes

- 6-point edges cannot (yet) be blended with Silk tools, so this grid and its associated surface are a final product at this stage.

## Properties

See also: Property View.

A 6x6 control grid, a **ControlGrid66_4** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

C1 - Inputs

- Data**Poly0** (`Link`): First control polygon.
- Data**Poly1** (`Link`): Second control polygon.
- Data**Poly2** (`Link`): Third control polygon.
- Data**Poly3** (`Link`): Fourth control polygon.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 4 corners.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `ControlGrid66_4`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

CubicCurve_6 CubicSurface_66 Silk
