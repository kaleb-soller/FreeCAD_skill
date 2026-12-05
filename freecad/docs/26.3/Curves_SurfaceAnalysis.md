# Curves SurfaceAnalysis
<!-- source: https://wiki.freecad.org/Curves_SurfaceAnalysis | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. RotationSweep DraftAnalysis Curves

| Curves SurfaceAnalysis |
| Menu location |
|---|
| Surfaces → Surface Analysis (Title) |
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

The **Curves SurfaceAnalysis** tool creates visual analysis maps on selected shapes.

Different analysis modes applied to a sphere. Left to right: none, Zebra, Rainbow, Isophote

## Usage

1. Select one or more sub shapes.
2. There are several ways to invoke the tool:

  - Press the Surface Analysis button.
  - Select the **Surfaces →  Surface Analysis** option from the menu. Note that a wrong name, **Title**, is used in the menu.

3. A **SurfaceAnalysis** object is created and a zebra texture is mapped on the selected objects.
4. Optionally edit the values in the Property View to choose a different mode and adjust the related properties (see Properties below).

## Notes

- The naming and the icon in the GUI seem to be preliminary...
- The object in the Tree view is always set to Hidden, and space bar can only switch visibility on but not off. The Data**Visibility** property in the Property editor still works properly for this task.

## Properties

See also: Property View.

A **SurfaceAnalysis** object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### View

AnalysisMode

- View**Direction** (`Vector`): Analysis Direction.
- View**Fixed** (`Bool`): Fix analysis direction to global coordinate system.
- View**Mode** (`Enumeration`): Analysis Mode.

  - `Zebra` (default): Applies a black and white pattern.
  - `Rainbow`: Applies a rainbow pattern.
  - `Isophote`: Applies a rainbow pattern but only shows stripes according to View**IsoAngles** and View**IsoTolerance**.

- View**Shading** (`FloatConstraint`): Amount of shading on the analysis overlay.

AnalysisOptions

- View**Color1** (`Color`): First color (Zebra, Rainbow, Isophote).
- View**Color2** (`Color`): Second color (Zebra, Rainbow, Isophote).
- View**IsoAngles** (`FloatList`): Angles of isophote curves.
- View**IsoTolerance** (`Float`): Angular tolerance of isophote curves.
- View**RainbowAngle1** (`FloatConstraint`): Start angle of the rainbow.
- View**RainbowAngle2** (`FloatConstraint`): End angle of the rainbow.
- View**StripesNumber** (`Integer`): Number of stripes (Zebra, Rainbow).
- View**StripesRatio** (`FloatConstraint`): Relative width of stripes (Zebra).

### Data

Group

- Data (Dynamic)**Sources** (`LinkList`): Input sub-shapes.

RotationSweep DraftAnalysis Curves Curves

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
