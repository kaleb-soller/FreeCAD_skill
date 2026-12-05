# Silk ControlGrid64 Surf44
<!-- source: https://wiki.freecad.org/Silk_ControlGrid64_Surf44 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid64_normal SubGrid33_2Grid64 Silk

| Silk ControlGrid64_Surf44 |
| Menu location |
|---|
| Silk → ControlGrid64_Surf44 |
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

The **Silk ControlGrid64_Surf44** command creates a ControlGrid64 from a CubicSurface_44.

A CubicSurface_44 and its underlying ControlGrid44 → The same CubicSurface_44 and the resulting dependent ControlGrid64

## Usage

1. Select a CubicSurface_44
2. There are several ways to invoke the command.

  - Press the  ControlGrid64_Surf44 button.
  - Select the **Silk →  ControlGrid64_Surf44** option from the menu.

3. A **ControlGrid64_Surf44** object, is created.

## Properties

See also: Property View.

A **ControlGrid64_Surf44** is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

ControlGrid64_Surf44

- Data**Input_Surf44** (`Link`): Reference 4X4 Surface.
- Data**direction_to_raise** (`String`): Default is `v`. parameter direction to raise (u or v).

ControlGrid64_normal

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

ControlGrid64_normal SubGrid33_2Grid64 Silk
