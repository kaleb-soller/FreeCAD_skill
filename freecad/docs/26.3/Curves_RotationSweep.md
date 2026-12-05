# Curves RotationSweep
<!-- source: https://wiki.freecad.org/Curves_RotationSweep | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. FlattenFace SurfaceAnalysis Curves

| Curves RotationSweep |
| Menu location |
|---|
| Surfaces → Rotation Sweep |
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

The **Curves RotationSweep** tool sweeps profiles along a spine (sweep path) or a point.

## Usage

1. Select a spine and some profiles in the 3D View.
2. There are several ways to invoke the tool:

  - Press the Rotation Sweep button.
  - Select the **Surfaces →  Rotation Sweep** option from the menu.

3. A **Rotation_Sweep** object is created.

## Notes

If the Data**TrimPath** is `false`, the Sweep surface will be extrapolated to fit the whole path.

## Properties

See also: Property View.

A **Rotation_Sweep** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

ExtraProfiles

- Data**ExtraProfiles** (`Integer`): Number of extra profiles.
- Data**FaceSupport** (`LinkSub`): Face support of the sweep path.

InputShapes

- Data**Profiles** (`LinkSubList`): The list of profiles to sweep.

Settings

- Data**SmoothTop** (`Bool`): Build a smooth top with extra profiles.
- Data**TrimPath** (`Bool`): Trim the sweep shape.
- Data (Hidden)**ViewProfiles** (`Bool`): Add profiles to the sweep shape.

FlattenFace SurfaceAnalysis Curves Curves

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
