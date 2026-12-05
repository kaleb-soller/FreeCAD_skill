# FreeGrid StorageGrid
<!-- source: https://wiki.freecad.org/FreeGrid_StorageGrid | version: 26.3 | category: User_Documentation -->

BitCartridgeHolder Sketch FreeGrid

| FreeGrid StorageGrid |
| Menu location |
|---|
| FreeeGrid → Storage grid |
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

The FreeGrid StorageGrid tool creates a storage grid.

This tool is part of the FreeGrid Workbench, an external workbench that can be installed with the Addon Manager.

## Usage

1. There are several ways to invoke the tool:

  - Press the Storage grid button.
  - Select the **FreeGrid →  Storage grid** option from the menu.

2. A storage grid is created with properties based on the current preferences.
3. Optionally select the object and change its properties in the Property editor.

## Properties

A FreeGrid StorageBox object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Grid features

- Data**Corner Connectors** (`Bool`): Default is `true`. Add cavities for corner connectors.
- Data**Extra Bottom Material** (`Length`): Default is `16 mm`. Extra thickness under the grid.
- Data**Is Subtractive** (`Bool`): Default is `false`. Create a grid suitable for subtractive manufacturing.

Magnet mount

- Data**Include Magnets** (`Bool`): Default is `true`. Include magnet receptacles.
- Data**Magnet Diameter** (`Length`): Default is `6 mm`. Diameter of the magnets.
- Data**Magnet Height** (`Length`): Default is `2 mm`. Height of the magnets.

Size

- Data**Depth** (`IntegerConstraint`): Default is `2`. Number of 50 mm units in the Y direction of the object.
- Data**Width** (`IntegerConstraint`): Default is `3`. Number of 50 mm units in the X direction of the object.

BitCartridgeHolder Sketch FreeGrid User documentation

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
