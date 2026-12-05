# Silk CubicCurve 4
<!-- source: https://wiki.freecad.org/Silk_CubicCurve_4 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. ControlPoly4 Point_onCurve Silk

| Silk CubicCurve 4 |
| Menu location |
|---|
| Silk → CubicCurve 4 |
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

The **Silk CubicCurve 4** command creates a parametric Bézier cubic curve, a CubicCurve_4 object, from a 4 point polygon or a 4 point segment polygon.

A 3D Bézier curve built from a ControlPoly4_2N object

These curves are used as primary curves to visualize the edges of primary surfaces and as curve segments controlling the layout of sub-surfaces on a primary surface.

4 point polygon → Primary curve → Points on curve added → 3 segment polygons between the points → 3 curve segments

## Usage

1. Select one of the following elements in the Tree View or in the 3D View:

  - One 4 point polygon for a primary curve.
  - One 4 point segment polygon for a curve segment.

2. There are several ways to invoke the tool.

  - Press the  CubicCurve_4 button.
  - Select the **Silk →  CubicCurve_4** option from the menu.

3. A cubic Bézier curve, a **CubicCurve_4** object, is created.
4. Optionally adjust parameters in the Property View.

## Notes

- The main purpose of creating curves is to preview what the edges of a surface will look like if the input poly is used in a control grid (curves themselves are not used directly to make surfaces, but they can share polys with them). Curves are also used by cutting them into segments, which in turn defines how to cut surfaces for blending.
- This is a Bézier cubic curve. A NURBS is Bézier when the number of control points equals the degree + 1. A cubic (degree 3) therefore has 4 control points. Béziers are the smoothest, highest quality NURBS. However, it is difficult to connect several of them in a satisfying manner. It is relatively easy to obtain tangency (G1) by aligning certain control points, but difficult to obtain curvature matching (G2), as this involves adjusting multiple control points at the same time. G3 is very difficult, and arguably pointless: in the attempt to smooth the join of two Bézier to G3, the control points must be moved to the point where one or both curves/surfaces become unrecognizable.
- So why use Bézier at all? They are still the best choice for individual curves/surfaces, and sometimes G1 is good enough to use them directly. For higher-quality work, Silk's design strategy is to use multiple Béziers for the broad strokes of the design, let them meet at sharp angles along a shared edge, and finally trim back and blend. This is not a new idea — the most expensive surfacing software for industrial design uses the same strategy: Bézier as far as it will take you, then careful blending of the edges/joints (Silk does not attempt to fully emulate those programs; this is just one point in common).
- Silk currently only works with cubics, but the plan is to move to degree 4 (5 control points), degree 5 (6 control points), and so on, as development continues. A few more functions are needed before cubics are considered "done." When higher degrees are introduced, cubics will remain the bread and butter of design — higher degrees will only be used when strictly necessary, since they are harder to use (someone has to define all those extra control points).

## Properties

See also: Property View.

A cubic curve, a **CubicCurve_4** object, is derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. It also has the following additional properties:

### Data

C1 - Inputs

- Data**Poly** (`Link`): Control polygon.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_type** (`String`): Default is `CubicCurve_4`. The workbench class used to create this object.
- Data**object_version** (`String`): The class version of this object.

ControlPoly4 Point_onCurve Silk
