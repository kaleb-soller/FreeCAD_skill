# FCGear TimingGearT
<!-- source: https://wiki.freecad.org/FCGear_TimingGearT | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. WormGear TimingGear Gear

| FCGear TimingGearT |
| Menu location |
|---|
| Gear → Timing Gear T-shape |
| Workbenches |
|---|
| Gear |
| Default shortcut |
|---|
| None |
| Introduced in version |
|---|
| v0.16 |
| See also |
|---|
| FCGear TimingGear |
|  |

## Description

The **FCGear TimingGearT** command creates a timing gear T …

Above: Timing gear T

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Timing Gear T-shape button in the toolbar.
  - Select the **Gear →  Timing Gear T-shape** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear TimingGearT object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

base

- Data**alpha** (`Length`): Default is `40°`. Angle of tooth flanks.
- Data**height** (`Length`): Default is `5 mm`. Extrusion height.
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**pitch** (`Length`): Default is `5 mm`. Pitch of gear.
- Data**tooth_height** (`Length`): Default is `5 mm`. Radial height of tooth.
- Data**u** (`Length`): Default is `5 mm`. Radial distance from tooth-head to pitch circle.

fillets

- Data**head_fillet** (`FloatConstraint`): Default is `0.4`. A fillet for the tooth-head, radius = head_fillet x module.
- Data**root_fillet** (`FloatConstraint`): Default is `0.4`. A fillet for the tooth-root, radius = root_fillet x module.

tolerance

- Data**backlash** (`Length`): Default is `0 mm`. The arc length on the pitch circle by which the tooth thickness is reduced.

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateTimingGearT.create()
gear.num_teeth = 12
gear.height = 5
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

WormGear TimingGear Gear
