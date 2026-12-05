# Silk ControlPoly4
<!-- source: https://wiki.freecad.org/Silk_ControlPoly4 | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicCurve_4 Silk

| Silk ControlPoly4 |
| Menu location |
|---|
| Silk → ControlPoly4 |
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

The **Silk ControlPoly4** command creates a 4 point control polygon, a ControlPoly4 object, and depending on the selected input elements a certain sub-type is automatically chosen that extracts the required information from one or two sketches, from two points, or from an edge polygon of a control grid.
: This polygon is intended to control a cubic Bezier curve (and four of them the control grid of a cubic Bezier surface).

A 3D control polygon built from two Node Sketches

Each control polygon is rather an interface between a certain control geometry and a cubic curve to be controlled.

3L sketch → Control polygon (ControlPoly4_3L) → Control polygon with added cubic curve

## Usage

1. This tool creates different objects with individual properties and calculation modes depending on the selected input elements:

  - **3L** mode: Select one sketch in the Tree View or in the 3D View containing a wire of 3 straight line segments.
  - **2N** mode: Select two node sketches in the Tree View or in the 3D View, each containing a circle, and a straight line starting at the circle center.
  - **FirstElement** mode: Select one sketch in the Tree View or in the 3D View containing an arbitrary combination of different lines. Only the first detected arc in the sketch is taken into account, or the first straight line if no arc exists in the sketch.
  - **GridEdge** mode: Select a point or a line one an edge of a ControlGrid44 in the Tree View.
  - **2X4P** mode: Select two ControlPoly4 objects in the Tree View or in the 3D View.
  - **2P** mode: Select two Point_onCurve objects in the Tree View or in the 3D View.

2. There are several ways to invoke the tool.

  - Press the  ControlPoly4 button.
  - Select the **Silk →  ControlPoly4** option from the menu.

3. According to the mode one of the following objects is created:

  - **ControlPoly4_3L**
  - **ControlPoly4_2N**
  - **ControlPoly4_FirstElement**
  - **ControlPoly4_GridEdge**
  - **ControlPoly4_2X4P**
  - **ControlPoly4_2P**

4. Optionally adjust parameters in the Property View.

## Notes

- 4 point control polygons are required input objects for several other Silk objects:

  - 1 of these is used to create a CubicCurve_4.
  - 1 of these in connection with 2 Point_onCurve objects is used to create a ControlPoly4_segment.
  - 4 of these are used to create a ControlGrid44.
  - 3 of these are used to create a ControlGrid44_Rotate.
  - 2 of these control polygons in connection with 2 ControlPoly6 objects are used to create a ControlGrid64.

- Editing the source sketches will automatically update the poly. Curves and surfaces attached to the poly will update as well. In your sketches, make sure to set the View**Hide dependent** property to `false`. This will give you live updates of polys (and curves, and surfaces) while you edit the sketches.
- Since polys are used to create surfaces as well as curves, and surfaces are what we are really after, poly creation is kept as an independent step. It is important to develop a feel for how a poly controls a curve. After creating a curve/surface, edit the sketches used to create the poly and observe how the curve/surface changes.
- Node sketches are intended to be placed on different planes, so that the resulting polys, curves, and surface edges are fully 3D. They are great for connecting to the endpoints of line sketches that are on different planes. Node sketches are typically created with the circle at the origin, and the sketch mapped to a new location and orientation using FreeCAD's mapping tools (found under the Data tab of the property view). In this manner, the circle is never edited, and the free endpoint of the line can be freely adjusted.
- A poly used in a grid/surface can be relinked to different sketches, so that all the work of making the grid/surface does not need to be redone — simply swap the sketch link and recompute (sketch links are also found under the Data tab of the property view).

## Properties

See also: Property View.

All **ControlPoly4** objects are derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherits all its properties. They also have the following common additional properties:

### Data

C2 - Outputs

- Data**Legs** (`Part::PropertyGeometryList`): Control segments.
- Data**Poles** (`VectorList`): Poles.

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_version** (`String`): The class version of this object.

 A **ControlPoly4_3L** also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Sketch** (`Link`): Reference Sketch.
- Data**Weights** (`FloatList`): Weights.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 3 lines.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_3L`. The workbench class used to create this object.

 A **ControlPoly4_2N** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Sketch0** (`Link`): Reference Sketch.
- Data**Sketch1** (`Link`): Reference Sketch.
- Data**Weights** (`FloatList`): Weights.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the circle-line in each node.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_2N`. The workbench class used to create this object.

 A **ControlPoly4_FirstElement** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Sketch** (`Link`): Reference Sketch.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Default is `1e-06`. Point-to-point connection tolerance for the 3 lines.

C2 - Outputs

- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_FirstElement`. The workbench class used to create this object.

 A **ControlPoly4_GridEdge** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Edge** (`Integer`): Selected grid edge (0 to 3).
- Data**Grid** (`Link`): Reference Grid.
- Data**reverse** (`Bool`): Default is `False`. Reverses the pole sequence.
- Data**tolerance** (`Float`): Not in use at the moment.

C2 - Outputs

- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_GridEdge`. The workbench class used to create this object.

 A **ControlPoly4_2X4P** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Poly4_0** (`Link`): Reference Sketch.
- Data**Poly4_0** (`Link`): Reference Sketch.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Point-to-point connection tolerance for the circle-line in each node.

C2 - Outputs

- Data**Weights** (`FloatList`): Weights.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_2X4P`. The workbench class used to create this object.

 A **ControlPoly4_2P** object also has the following individual additional properties:

### Data

C1 - Inputs

- Data**Point0** (`Link`): First reference pointOnCurve object.
- Data**Point1** (`Link`): Second reference pointOnCurve object.
- Data**Scale0** (`Float`): Scales the start tangent (sum with Scale1 should be less than 3.0 or total length).
- Data**Scale0_abs** (`Bool`): Start tangent scale type (False = relative, True = absolute).
- Data**Scale1** (`Float`): Scales the end tangent (sum with Scale0 should be less than 3.0 or total length).
- Data**Scale1_abs** (`Bool`): End tangent scale type (False = relative, True = absolute).
- Data**Weights** (`FloatList`): Weights.
- Data**reverse** (`Bool`): Default is `False`. Reverses the parameter direction.
- Data**tolerance** (`Float`): Not in use at the moment.

C3 - Identifiers

- Data**object_type** (`String`): Default is `ControlPoly4_2P`. The workbench class used to create this object.

CubicCurve_4 Silk
