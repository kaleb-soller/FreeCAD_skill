# FCGear CycloidRack
<!-- source: https://wiki.freecad.org/FCGear_CycloidRack | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. CycloidGear BevelGear Gear

| FCGear CycloidRack |
| Menu location |
|---|
| Gear → Cycloid Rack |
| Workbenches |
|---|
| Gear |
| Default shortcut |
|---|
| None |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| FCGear CycloidGear |
|  |

## Description

The **FCGear CycloidRack** command creates a cycloid gear rack with spur gearing by default that can also be transformed into a helical gearing or a double helical gearing.

Cycloid racks from left to right: Spur gearing, helical gearing, double helical gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Cycloid Rack button in the toolbar.
  - Select the **Gear →  Cycloid Rack** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear CycloidRack object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**numpoints** (`Integer`): Default is `15`. Number of points for spline.

base

- Data**add_endings** (`bool`): If `true` (default), then the total length of the rack is teeth * pitch. If `false`, then the rack starts with a tooth-flank.
- Data**height** (`Length`): Default is `5 mm`. Value of the gear width.
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**rack** (`PythonObject`): Python gear object.
- Data**thickness** (`Length`): Default is `5 mm`. Thickness of the uncut part of the rack.

computed

- Data**transverse_pitch** (`Length`): (read-only) Pitch in the transverse plane.

cycloid

- Data**inner_diameter** (`Float`): Default is `7.5`. Diameter of the rolling circle of hypocycloid, normalized by the Data**module** (see Notes).
- Data**outer_diameter** (`Float`): Default is `7.5`. Diameter of the rolling circle of epicycloid, normalized by the Data**module** (see Notes).

fillets

- Data**head_fillet** (`Float`): Default is `0`.
- Data**root_fillet** (`Float`): Default is `0`.

helical

- Data**double_helix** (`Bool`): Default is `false`, `true` creates a double helix rack (see Notes).
- Data**helix_angle** (`Angle`): Default is `0°`. With the helix angle β a helical rack is created (positive value → rotation direction right, negative value → rotation direction left).

involute

- Data**module** (`Length`): Default is `1 mm`. The module multiplied by Pi equals the pitch, the distance between corresponding points on adjacent teeth (see Notes).

precision

- Data**simplified** (`Bool`): Default is `false`. If `true` the rack is drawn with a constant number of teeth to avoid topological renaming.

tolerance

- Data**clearance** (`Float`): Default is `0.25` (see Notes).
- Data**head** (`Float`): Default is `0`. Additional length of the tip of the teeth, normalized by the Data**module**.

version

- Data**version** (`String`):

## Notes

See FCGear CycloidGear.

## Useful formulas

See FCGear CycloidGear.

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateCycloidRack.create()
gear.num_teeth = 20
gear.helix_angle = 20
gear.height = 10
gear.double_helix = True
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

CycloidGear BevelGear Gear
