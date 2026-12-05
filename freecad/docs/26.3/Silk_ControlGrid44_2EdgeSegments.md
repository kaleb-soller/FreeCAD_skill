# Silk ControlGrid44 2EdgeSegments
<!-- source: https://wiki.freecad.org/Silk_ControlGrid44_2EdgeSegments | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid44_EdgeSegment ControlPoly6 Silk

| Silk ControlGrid44_2EdgeSegments |
| Menu location |
|---|
| Silk → ControlGrid44_2EdgeSegments |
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

The **Silk ControlGrid44_2EdgeSegments** command creates a segment grid, a ControlGrid44 object, from a primary surface and two curve segments from two of its edge curves.

A rectangular corner segment cut from a CubicSurface_44

Primary surface and two curve segments → Resulting segment grid on the surface

## Usage

1. Select in the 3D View:

  1. A primary surface.
  2. A curve segment (based on a segment polygon) that matches with a portion of an edge curve of that surface.
  3. Another CubicCurve_4 curve segment that matches with a portion of an adjacent edge curve of that surface.
: (the two partial curves cannot be on opposite edges of the surface).

2. There are several ways to invoke the command.

  - Press the  ControlGrid44_2EdgeSegments button.
  - Select the **Silk →  ControlGrid44_2EdgeSegments** option from the menu.

3. A segment grid, a **ControlGrid44_2EdgeSegments** object, is created.

## Notes

- The resulting grid represents a "rectangular" cut of the input surface, cut in both u and v to match the CubicCurve_4 segments along the surface edges.
- Used in pairs, to create a ControlGrid64_2Grid44 for a transition surface, to blend edges of two CubicSurface_44 objects and produce a continuous (G2) contour. Also used to re-create the portions of the original surface that are to be preserved and not blended.
- See the ControlGrid44_EdgeSegment for how to prepare the CubicCurve_4 segments used in selection items 2 and 3 — the same technique applies here.

## Properties

See also: Property View.

A segment grid, a **ControlGrid44_2EdgeSegments** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

C1 - Inputs

- Data**NL_Curve_a** (`Link`): First reference curve.
- Data**NL_Curve_b** (`Link`): Second reference curve.
- Data**NL_Surface** (`Link`): Reference Surface.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 4 corners.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `ControlGrid44_2EdgeSegments`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlGrid44_EdgeSegment ControlPoly6 Silk
