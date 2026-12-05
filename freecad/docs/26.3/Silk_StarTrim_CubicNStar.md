# Silk StarTrim CubicNStar
<!-- source: https://wiki.freecad.org/Silk_StarTrim_CubicNStar | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicNStarSurface_NStar66 SilkPose Silk

| Silk StarTrim_CubicNStar |
| Menu location |
|---|
| Silk → StarTrim_CubicNStar |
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

The **Silk StarTrim_CubicNStar** command creates a blended corner collar, a StarTrim_CubicNStar object, from a blended corner surface.

A blended corner surface → Resulting blended corner collar

## Usage

1. Select a blended corner surface
2. There are several ways to invoke the command.

  - Press the  StarTrim_CubicNStar button.
  - Select the **Silk →  StarTrim_CubicNStar** option from the menu.

3. A blended corner collar, a **StarTrim_CubicNStar** object, is created.

## Notes

- If eliminating pinching in poor corner geometry is required in a blended multi corner surface, this tool can cut-out its center, leaving a collar that can be patched with a standard Filling surface.

: (- Which tool(s) could be used, and how to obtain the edge curves? -)

## Properties

See also: Property View.

A blended corner collar, a **StarTrim_CubicNStar** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional property:

### Data

StarTrim_CubicNStar

- Data**CubicNStar** (`Link`): Base Surface star.
- Data**NSurf_center** (`Part::PropertyGeometryList`): N Cubic Surfaces, center section.
- Data**NSurf_lag** (`Part::PropertyGeometryList`): N Cubic Surfaces, lagging edge section.
- Data**NSurf_lead** (`Part::PropertyGeometryList`): N Cubic Surfaces, leading edge section.
- Data**NSurf_main** (`Part::PropertyGeometryList`): N Cubic Surfaces, main corner section.

CubicNStarSurface_NStar66 SilkPose Silk
