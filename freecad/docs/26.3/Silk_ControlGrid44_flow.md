# Silk ControlGrid44 flow
<!-- source: https://wiki.freecad.org/Silk_ControlGrid44_flow | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid44_Rotate CubicSurface_44 Silk

| Silk ControlGrid44_flow |
| Menu location |
|---|
| Silk → ControlGrid44_flow |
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

The **Silk ControlGrid44_flow** command creates a 4x4 flow grid, a ControlGrid44_flow object, from a control grid, a rotate grid, or another  flow grid.

## Usage

1. Select a control grid, a rotate grid, or a  flow grid.
2. There are several ways to invoke the command.

  - Press the  ControlGrid44_flow button.
  - Select the **Silk →  ControlGrid44_flow** option from the menu.

3. A 4x4 flow grid, a **Silk_ControlGrid44_flow** object, is created.

## Notes

- Compared to a 4x4 control grid or a 4x4 rotate grid, a 4x4 flow grid will have more gradual internal changes, at the cost of less predictable tangency across edges. This can help untangle and "puff up" basic grids. Various parameters allow scaling of the effect, restoring specific tangencies, and maintaining G1 "mirrorability" in the plane of each edge (if the edge was planar and G1-mirrorable in the original grid).
- A 4x4 flow grid can also be used as input into another 4x4 flow grid (there is no clear reason to do this, but it is possible).

## Properties

See also: Property View.

A 4x4 flow grid, a **Silk_ControlGrid44_flow** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

Part

- Data (hidden)**_Part_ShapeCache** (`ShapeCache`): Shape cache.

ControlGrid44_Rotate CubicSurface_44 Silk
