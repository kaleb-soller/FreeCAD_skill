# FreeGrid BitCartridgeHolder
<!-- source: https://wiki.freecad.org/FreeGrid_BitCartridgeHolder | version: 26.3 | category: User_Documentation -->

StorageBox StorageGrid FreeGrid

| FreeGrid BitCartridgeHolder |
| Menu location |
|---|
| FreeeGrid → Bit cartridge holder |
| Workbenches |
|---|
| FreeGrid |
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

The FreeGrid BitCartridgeHolder tool creates a bit cartridge holder.

This tool is part of the FreeGrid Workbench, an external workbench that can be installed with the Addon Manager.

## Usage

1. There are several ways to invoke the tool:

  - Press the Bit cartridge holder button.
  - Select the **FreeGrid →  Bit cartridge holder** option from the menu.

2. A bit cartridge holder is created with properties based on the current preferences.
3. Optionally select the object and change its properties in the Property editor.

## Properties

A FreeGrid BitCartridgeHolder object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Bit Cartridge Holder features

- Data**Side Length** (`Length`): Default is `15.0 mm`. Length of the longest side of the holder.

Box features

- Data**Floor Support** (`Bool`): Default is `true`. Add integral floor support.

Magnet mount

- Data**Magnet Diameter** (`Length`): Default is `6 mm`. Diameter of the magnets.
- Data**Magnet Height** (`Length`): Default is `2 mm`. Height of the magnets.
- Data**Magnet Option** (`Enumeration`): Default is `allIntersections`. Positions of the magnets. The other options are: `cornersOnly` and `noMagnets`.

Position on grid

- Data**Position X** (`IntegerConstraint`): Default is `0`. Object position on the grid along the X axis. Starts at zero.
- Data**Position Y** (`IntegerConstraint`): Default is `0`. Object position on the grid along the Y axis. Starts at zero.

Size

- Data**Depth** (`IntegerConstraint`): Default is `1`. Number of 50 mm units in the Y direction of the object.
- Data**Height** (`Length`): Default is `50 mm`. Height of the object.
- Data**Width** (`IntegerConstraint`): Default is `1`. Number of 50 mm units in the X direction of the object.

StorageBox BitCartridgeHolder FreeGrid User documentation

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
