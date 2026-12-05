# Ship Tank
<!-- source: https://wiki.freecad.org/Ship_Tank | version: 26.3 | category: User_Documentation -->

Create a new ship weight Tank capacity curve Ship

| Ship Tank |
| Menu location |
|---|
| Weights → Create a new tank |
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

The Ship Tank tool creates a new tank instance in a ship instance.

Tank instances are so far similar to **Weight instances** (see Ship Weight), i.e. they act as weights that shall be considered for the center of gravity and displacement computation. However, they have small differences in the inputs required to setup a tank instance, as well as in the way its contribution to the ship weight is computed. Along this line tanks can only be created on top of solid/volumetric geometries, and the density is not queried until they are added to a **load condition** (see Ship LoadCondition). Afterwards, their contribution to the ship weight and center of gravity will depend on the filling level (to be defined in the **load condition**) and the ship roll and trim angle, as long as the fluid inside reshapes, effectively affecting the gravity center position (the so-called free-surface effect).

## Usage

In order to create a weight, select the tank solid geometry (the interior of the tank that will be eventually filled with fluids) and invoke **Weights →  Create a new tank**.

The task panel is shown, where you must select the **Ship instance** (see Ship CreateShip) in which the tank shall be added.

When the Accept button is pressed, a new tank instance is created inside the chosen **Ship instance**.

## Tutorials

- FreeCAD-Ship s60 tutorial
- FreeCAD-Ship s60 tutorial (II)

Create a new ship weight Tank capacity curve Ship User documentation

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
