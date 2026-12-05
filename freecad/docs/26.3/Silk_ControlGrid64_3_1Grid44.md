# Silk ControlGrid64 3 1Grid44
<!-- source: https://wiki.freecad.org/Silk_ControlGrid64_3_1Grid44 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid64_2Grid44 ControlGrid64_normal Silk

| Silk ControlGrid64_3_1Grid44 |
| Menu location |
|---|
| Silk → ControlGrid64_3_1Grid44 |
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

The **Silk ControlGrid64_3_1Grid44** command creates a 6x4 corner fillet grid, a ControlGrid64_3_1Grid44 object, from a control grid selected by one of its corner vertices.

A ControlGrid44 (select its lower left corner) → Resulting ControlGrid44

## Usage

1. Select a control grid by one of its corner vertices in the 3DView.
2. There are several ways to invoke the command.

  - Press the  ControlGrid64_3_1Grid44 button.
  - Select the **Silk →  ControlGrid64_3_1Grid44** option from the menu.

3. A corner fillet grid, a **ControlGrid64_3_Grid44** object, is created.

## Notes

- This results in a "triangle" grid that "flows" to eliminate the selected corner.
- A typical use is to round a corner in a set of surfaces segmented from a larger surface. The two edges remaining from the original grid are of type poly4, and the new curved edge is of type poly6 (a fully collapsed poly6 edge is hidden where the two edges of the original grid met).
- This grid is not intended to produce a final surface, but is instrumental as a stepping stone: a high-quality surface is built off the new curved edge, which eventually replaces this "triangle."
- Use this grid to create a CubicSurface_64 for temporary and cheap visualization.

## Properties

See also: Property View.

A corner fillet grid, a **ControlGrid64_3_Grid44** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

ControlGrid64_3_1Grid44

- Data**ControlGrid44** (`Link`): Reference Bezier Surface.
- Data**Corner** (`Float`): Corner blending curve.
- Data**Legs** (`GeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

ControlGrid64_2Grid44 ControlGrid64_normal Silk
