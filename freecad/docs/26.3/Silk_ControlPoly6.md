# Silk ControlPoly6
<!-- source: https://wiki.freecad.org/Silk_ControlPoly6 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlGrid44_EdgeSegments CubicCurve_6 Silk

| Silk ControlPoly6 |
| Menu location |
|---|
| Silk → ControlPoly6 |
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

The **Silk ControlPoly6** command creates a 6 point control polygon, a ControlPoly6 object, and depending on the selected input elements a certain sub-type is automatically chosen that extracts the required information from one or two sketches, or from one or two 4 point control polygons.
: This polygon is intended to control a cubic curve (and four of them the control grid of a cubic surface).

A ControlPoly6 generated from a six point line sketch.

It is mostly intended for blending existing Bézier curves or curve segments.

2 selected adjacent curve segments → Resulting blend polygon → Intended blend curve

## Usage

1. This tool creates different objects with individual properties and calculation modes depending on the selected input elements:

  - **5L** mode: Select one Sketch in the Tree View or in the 3D View containing a wire of 5 straight line segments.
  - **2N** mode: Select two extended node sketches in the Tree View or in the 3D View, each containing a circle, a straight line starting at the circle center, and a second line starting at the endpoint of the first line.
  - **FirstElement** mode: Select one sketch in the Tree View or in the 3D View containing an arbitrary combination of different lines. Only the first detected arc in the sketch is taken into account, or the first straight line if no arc exists in the sketch.
  - **Bezier** mode: Select one ControlPoly4 in the Tree View or in the 3D View. This produces an exact match in ControlPoly6 format.
  - **FilletBezier** mode: Select two ControlPoly4 objects, that are connected at one end, in the Tree View or in the 3D View. This produces a G2 blend.

2. There are several ways to invoke the command.

  - Press the  ControlPoly6 button.
  - Select the **Silk →  ControlPoly6** option from the menu.

3. According to the mode one of the following objects is created:

  - **ControlPoly6_5L**.
  - **ControlPoly6_2N**.
  - **ControlPoly6_FirstElement**.
  - **ControlPoly6_Bezier**.
  - **ControlPoly4_FilletBezier**.

4. Optionally adjust parameters in the Property View.

## Notes

- 6 point control polygons are required input objects for several other Silk objects:

  - 1 of these is used to create a CubicCurve_6.
  - 4 of these are used to create a ControlGrid66.
  - 2 of these control polygons in connection with 2 ControlPoly4 objects are used to create a ControlGrid64.

- This control polygon is used to produce non-Bezier cubic curves and/or surfaces (number of control points greater than degree + 1). It only guarantees G2 internally. Its benefit is that it allows controlling curvature at connection points/edges to cubic Bezier curves/surfaces, which is why it is mostly intended for blending existing Bezier curves/curve-segments.

  - This is Bezier curve blending, the main use case, and it offers a good preview of how blending grids/surfaces will work. The hard corner between the two Bezier curves disappears, and the start and end of the poly match the original curves up to G2.
  - If you choose to build ControlPoly6, ControlGrid64, and ControlGrid66 objects manually, you will likely sometimes find yourself with a ControlPoly4 or a CubicCurve_4 in a location where a ControlPoly6 would be preferable. Silk can always convert a CubicCurve_4 to a ControlPoly6 exactly; the reverse is not true. All Beziers have an exact matching ControlPoly6, but a random ControlPoly6 does not generally have a matching Bezier.
  - 6-point cubic curves/surfaces are intended to be generated automatically by other tools, because of their G2 connection properties. Even when generated automatically, this poly is not generally recommended for direct use in building grids/surfaces (though it is allowed). The one genuinely valuable use case, in the context of the official workflow, is studying a set of Beziers and their blends in 2D before building the surfaces in 3D — very useful, for example, on the mirror plane of a design when it is not yet certain how many Beziers and blends the design requires.

## Properties

See also: Property View.

All **ControlPoly6** objects are derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. They also have the following common additional properties:

### Data

C1 - Inputs

- Data**Weights** (`FloatList`): Weights.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_version** (`String`): The class version of this object.

 A **ControlPoly6_5L** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Sketch** (`Link`): Reference Sketch.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 5 lines.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly6_5L`. The workbench class used to create this object.

 A **ControlPoly6_2N** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Sketch0** (`Link`): Reference Sketch.
- Data**Sketch1** (`Link`): Reference Sketch.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the circle-line in each node.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly6_2N`. The workbench class used to create this object.

A **ControlPoly6_FirstElement** object also has the following individual additional properties:

A **ControlPoly6_Bezier** object also has the following individual additional properties:

A **ControlPoly4_FilletBezier** object also has the following individual additional properties:

ControlGrid44_EdgeSegments CubicCurve_6 Silk
