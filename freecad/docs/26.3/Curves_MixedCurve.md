# Curves MixedCurve
<!-- source: https://wiki.freecad.org/Curves_MixedCurve | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. EditableSpline ExtendCurve Curves

| Curves MixedCurve |
| Menu location |
|---|
| Curves → Mixed curve |
| Workbenches |
|---|
| Curves |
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

The **Curves MixedCurve** tool creates a 3D intersection curve, a Mixed_curve object, of two projected curves. Optionally it can connect each source curve and the intersection curve with a ruled surface.

## Usage

1. Select two curves.
2. There are several ways to invoke the tool:

  - Press the Mixed curve button.
  - Select the **Curves →  Mixed curve** option from the menu.

3. A **Mixed_Curve** object is created.
4. In the Property View edit the Data**Direction1** and Data**Direction2** properties to set the projection directions.
This is optional if both selected curves were made with the Sketcher Workbench.

## Notes

- Projection directions are automatically detected if possible. In case of Sketcher curves, the normal of the sketch plane is used.
- The Data**Direction1** and Data**Direction2** properties override automatically detected directions. It is mandatory to enter values manually if it is not possible to detect a direction automatically.

## Properties

See also: Property View.

A **Mixed_Curve** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Mixed Curve

- Data**Direction1** (`Vector`): Projection direction of the shape in the Data**Shape1** property. If vector is null the shape's placement is used.
- Data**Direction2** (`Vector`): Projection direction of the shape in the Data**Shape2** property. If vector is null the shape's placement is used.
- Data**Fill Face1** (`Bool`): If `true` ruled surfaces are created between the shape in the Data**Shape1** property and the resulting Mixed_Curve. (default is `false`)
- Data**Fill Face2** (`Bool`): If `true` ruled surfaces are created between the shape in the Data**Shape2** property and the resulting Mixed_Curve. (default is `false`)
- Data**Shape1** (`Link`): Link to the first selected shape.
- Data**Shape2** (`Link`): Link to the second selected shape.

Shape Approximation

- Data**Active** (`Bool`): Use Approximation.
- Data**Approx Tolerance** (`Float`): Approximation tolerance.
- Data**Continuity** (`Enumeration`): Desired continuity of the curves. Options: `C0`, `C1`, `G1`, `C2`, `G2`, `C3` (default), `CN`
- Data**Degree Max** (`Integer`): Maximum degree of the curve. (default is `5`)
- Data**Degree Min** (`Integer`): Minimum degree of the curve. (default is `3`)
- Data**Extension Proxy** (`PythonObject`): Proxy object of the approximation extension.
- Data**Parametrization** (`Enumeration`): Parametrization type.

  - `ChordLength`:
  - `Centripetal`:
  - `Uniform`:

- Data**Samples** (`Integer`): Number of samples.

EditableSpline ExtendCurve Curves Curves

- Curves IsoCurve, Curves JoinCurve, Curves ParametricComb, Curves ParametricSolid, .................
User documentation

- **Getting started**
- **Installation:** Download, Windows, Linux, Mac, Additional components, Docker, AppImage, Ubuntu Snap
- **Basics:** About FreeCAD, Interface, Mouse navigation, Selection methods, Object name, Preferences, Workbenches, Document structure, Properties, Help FreeCAD, Donate

---

- **Help:** Tutorials, Video tutorials
- **Workbenches:** Std Base, Assembly, BIM, CAM, Draft, FEM, Inspection, Material, Mesh, OpenSCAD, Part, PartDesign, Points, Reverse Engineering, Robot, Sketcher, Spreadsheet, Surface, TechDraw, Test Framework

---

- **Addons:** Addon Manager, External workbenches, Scripting and macros

---

- **Hubs:** User hub, Power users hub, Developer hub
