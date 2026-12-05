# Silk SilkPose
<!-- source: https://wiki.freecad.org/Silk_SilkPose | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CubicNStarSurface_NStar66 Reload_Silk Silk

| Silk SilkPose |
| Menu location |
|---|
| Silk → SilkPose |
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

The **Silk SilkPose** command creates a SilkPose object, a support with a 3D placement calculated from linked references, intended to attach sketches.

A SilkPose object on a surface corner (the long line represents its x-axis the short one its y-axis)

## Usage

1. There are several options to select elements in the 3D View:

  - Select 1 vertex. Uses the parent object's placement for orientation, sets PR mode.
  - Select 1 vertex and an element belonging to an object that has a placement to use for orientation, sets PR mode.
  - Select 3 vertices of 1, 2, or 3 objects. Derives the orientation from the vertices, sets 3P mode.

2. There are several ways to invoke the command.

  - Press the  SilkPose button.
  - Select the **Silk →  SilkPose** option from the menu.

3. One of the following objects is created:

  - A **SilkPose_PR** object if the first or second selection option was chosen.
  - A **SilkPose_3P** object if the third selection option was chosen.

## Properties

See also: Property View.

All **SilkPose** objects are derived from a Part feature, or more precise a `Part::FeaturePython` object, and inherit all its properties. They also have the following common additional properties:

### Data

C3 - Identifiers

- Data**internalName** (`String`): The permanent internal FreeCAD name for this object.
- Data**object_version** (`String`): The class version of this object.

 A **SilkPose_PR** also has the following individual additional properties:

### Data

C1.1 - ref inputs

- Data**position_ref** (`LinkSub`): The subObject (vertex) used to define position.
- Data**rotation_ref** (`Link`): The object used to define rotation.

C1.2 - direct inputs

- Data**relative_axes** (`Enumeration`): Default is `XY`. The relative orientation to the rotation reference (XY, XZ, or YZ).
- Data**symbol_scale** (`Float`): Default is `20.0`. The overall size of the 3D symbol.

C3 - Identifiers

- Data**object_type** (`String`): Default is `SilkPose_PR`. The workbench class used to create this object.

 A **SilkPose_3P** also has the following individual additional properties:

### Data

C1.1 - ref inputs

- Data**O_ref** (`LinkSub`): The subObject (vertex) used to define origin.
- Data**X_ref** (`LinkSub`): The subObject (vertex) used to define x direction.
- Data**Y_ref** (`LinkSub`): The subObject (vertex) used to define y direction.

C1.2 - direct inputs

- Data**swap_XY** (`Bool`): Default is `False`. Swaps X and Y references.

C1.3 - direct inputs

- Data**flip_X** (`Bool`): Default is `False`. Reverses the x direction.
- Data**flip_Y** (`Bool`): Default is `False`. Reverses the y direction.
- Data**relative_axes** (`Enumeration`): Default is `XY`. The relative orientation to the rotation reference (XY, XZ, or YZ).

C1.4 - direct inputs

- Data**symbol_scale** (`Float`): Default is `20.0`. The overall size of the 3D symbol.

C3 - Identifiers

- Data**object_type** (`String`): Default is `SilkPose_3P`. The workbench class used to create this object.

CubicNStarSurface_NStar66 Reload_Silk Silk
