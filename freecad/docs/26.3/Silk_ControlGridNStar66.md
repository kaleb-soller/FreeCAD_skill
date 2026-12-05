# Silk ControlGridNStar66
<!-- source: https://wiki.freecad.org/Silk_ControlGridNStar66 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. SubGrid63_2Surf64 CubicNStarSurface_NStar66 Silk

| Silk ControlGridNStar66 |
| Menu location |
|---|
| Silk → ControlGridNStar66 |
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

The **Silk ControlGridNStar66** command creates a blended multi corner grid, a ControlGridNStar66 object, from three or more corner sub-grids.

An N-star grid blending a star-shaped corner where multiple surfaces meet

6 corner sub-grids → Resulting N6 blended corner grid

## Usage

1. Select all corner sub-grids surrounding the gap sequentially in counter-clockwise direction (looking from the outer side).
2. There are several ways to invoke the command.

  - Press the  ControlGridNStar66 button.
  - Select the **Silk →  ControlGridNStar66** option from the menu.

3. A blended corner grid, a **ControlGridNStar66** object, is created.

## Notes

- This tool finally fills the gap prepared with surrounding corner sub-grids to blend a corner where three or more blended edge surfaces meet.

## Properties

See also: Property View.

A blended multi corner grid, a**ControlGridNStar66** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

ControlGridNStar66_NSub

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data (hidden)**N** (`Integer`): Shows the number of surfaces to blend.
- Data**SquishDiag4** (`Integer`): Default is `0`. Squish diagonal.
- Data**StarGrid** (`PythonObject`): Poles.
- Data**SubList** (`LinkList`): Reference Sub-Grids.

SubGrid63_2Surf64 CubicNStarSurface_NStar66 Silk
