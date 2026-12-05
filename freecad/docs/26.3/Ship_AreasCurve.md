# Ship AreasCurve
<!-- source: https://wiki.freecad.org/Ship_AreasCurve | version: 26.3 | category: User_Documentation -->

Create a new ship Hydrostatics Ship

| Ship AreasCurve |
| Menu location |
|---|
| Ship design → Areas curve |
| Workbenches |
|---|
| Ship |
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

Plot the transversal areas curve

Design draft transversal areas curve

The transversal areas curve offers really valuable information in the first stages of a ship's design, as it gives an idea of the shape and volume distribution of the ship.

Special attention should be paid to the eventual shoulders of the curve, which would indicate a large ship resistance (less efficiency in other words).

## Usage

In order to compute the transversal areas curve, select a **Ship instance** (see Ship CreateShip), and invoke **Ship design →  Areas curve**.

The task panel and a free-surface annotation in the 3D view are shown. The annotation is temporary and will be removed when you close the tool, so don't worry about that.

By default the design ship draft is selected, as well as a null trim angle. You are free to edit both fields. Each time the draft and trim data is edited some basic information regarding the submerged part of the ship is updated in the text box.

You can also select the number of transversal sections to be considered. The larger the number of sections the better resolution will be obtained, at a cost of longer computation time.

When you press the Accept button, the computation starts. It may hang FreeCAD for a while, be patient. When the computation finishes a plot of the transversal areas curve is created, as well as a spreadsheet with that information.

## Tutorials

- FreeCAD-Ship s60 tutorial
- FreeCAD-Ship s60 tutorial (II)

Create a new ship Hydrostatics Ship User documentation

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
