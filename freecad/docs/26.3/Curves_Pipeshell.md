# Curves Pipeshell
<!-- source: https://wiki.freecad.org/Curves_Pipeshell | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. PipeshellProfile GordonSurface Curves

| Curves Pipeshell |
| Menu location |
|---|
| Surfaces → Pipeshell |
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

The **Curves Pipeshell** tool creates a Pipeshell sweep object.

## Usage

1. Select the edge that builds the sweep path in the 3D View.
2. Select one or more required profiles in the Tree View.
3. There are several ways to invoke the tool:

  - Press the Pipeshell button.
  - Select the **Surfaces →  Pipeshell** option from the menu.

4. A **PipeShell** object is created.
5. Optionally edit the values in the Property View to choose a different sweeping algorithm, or a different output shape and adjust the related properties (see Properties below).

## Properties

See also: Property View.

A **PipeShell** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Main

- Data**Mode** (`Enumeration`): PipeShell mode used to select the sweeping algorithm:

  - `Frene` (default): ...
  - `DiscreteTrihedron`: ...
  - `FixedTrihetron`: ...
  - `Binormal`: ...
  - `ShapeSupport`: ...
  - `AuxiliarySpine`: ...

- Data**Output** (`Enumeration`): Determines the shape of the object:

  - ` Sections` (default): ...
  - `Lofted Sections`: ...
  - `Surface`: ...

- Data**Profiles** (`LinkList`):: Profiles that are swept along spine.
- Data**Spine** (`LinkSubList`): Sweep path.

Mode

- Data (Hidden)**Auxiliary** (`Link`): Auxiliary spine.
- Data (Hidden)**Contact** (`Enumeration`): Type of contact to auxiliary spine.

  - `NoContact` (default): ...
  - `Contact`: ...
  - `ContactOnBorder`: ...

- Data (Hidden)**Corrected** (`Bool`): Corrected Frenet.
- Data (Hidden)**Direction** (`Vector`): Direction of the Binormal and FixedTrihedron modes.
- Data (Hidden)**EquiCurvi** (`Bool`): Curvilinear equivalence.
- Data (Hidden)**Location** (`Vector`): Location of the FixedTrihedron mode.
- Data (Hidden)**Support** (`Link`): Shape of the ShapeSupport mode.

Settings

- Data**MaxDegree** (`Integer`): Maximum degree of the generated surface.
- Data**MaxSegments** (`Integer`): Maximum number of segments of the generated surface.
- Data**Samples** (`Integer`): Number of samples for preview.
- Data**Solid** (`Bool`): Make solid object.
- Data**Tol3d** (`Float`): Tolerance 3D.
- Data**TolAng** (`Float`): Tolerance angular.
- Data**TolBound** (`Float`): Tolerance boundary.

## Notes

- *Pipeshell* needs a wire object (as the sweep path), and at least one *Pipeshell Profile*.
- The two tools *Pipeshell* and *Pipeshell Profile* work together as an "Advanced" Sweep tool.

PipeshellProfile GordonSurface Curves Curves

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
