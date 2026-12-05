# Silk ControlGrid44 EdgeSegment
<!-- source: https://wiki.freecad.org/Silk_ControlGrid44_EdgeSegment | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicSurface_44 ControlGrid44_2EdgeSegments Silk

| Silk ControlGrid44_EdgeSegment |
| Menu location |
|---|
| Silk → ControlGrid44_EdgeSegment |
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

The **Silk ControlGrid44_EdgeSegment** command creates a stripe grid, a ControlGrid44_EdgeSegment object, from a primary surface and one curve segment from one of its edge curves.

A full-strip edge segment cut from a CubicSurface_44

Primary surface and a curve segment → Resulting stripe grid on the surface

## Usage

1. Select in the 3D View:

  1. A primary surface.
  2. A curve segment (based on a segment polygon) that matches with a portion of an edge curve of that surface.

2. There are several ways to invoke the command.

  - Press the  ControlGrid44_EdgeSegment button.
  - Select the **Silk →  ControlGrid44_EdgeSegment** option from the menu.

3. A stripe grid, a **ControlGrid44_EdgeSegment** object, is created.

## Notes

- The resulting grid represents a strip of the input surface, cut in either u or v to match the CubicCurve_4 segment along the surface edge.
- Used in pairs to create a ControlGrid64_2Grid44 for a transition surface, to blend edges of CubicSurface_44 objects and produce a continuous (G2) contour. Also used to re-create the portions of the original surface that are to be preserved and not blended.
- The edge of a surface cannot yet be cut/segmented directly with points. Instead, a CubicCurve_4 matching the entire edge of the surface is cut. This separate CubicCurve_4 is obtained by using the same poly that went into the surface's grid — so if curves were applied to the polys along the way (recommended), this edge curve already exists in the model. Segment this curve by creating 2 Point_onCurve objects, a ControlPoly4_segment, and applying a CubicCurve_4 to that segment.
- A direct-cutting feature is planned, but since a practical workaround above already exists, it is a low priority.

## Properties

See also: Property View.

A stripe grid, a **ControlGrid44_EdgeSegment** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

C1 - Inputs

- Data**NL_Curve** (`Link`): Reference curve.
- Data**NL_Surface** (`Link`): Reference surface.
- Data**reverse** (`Bool`): Default is `False`. Reverses the surface normal direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 4 corners.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.
- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `ControlGrid44_EdgeSegment`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

CubicSurface_44 ControslGrid44_2EdgeSegments Silk
