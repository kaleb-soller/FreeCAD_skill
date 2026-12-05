# FCGear InternalInvoluteGear
<!-- source: https://wiki.freecad.org/FCGear_InternalInvoluteGear | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. InvoluteGear InvoluteRack Gear

| FCGear InternalInvoluteGear |
| Menu location |
|---|
| Gear → Internal Involute Gear |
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
| FCGear InvoluteGear |
|  |

## Description

The **FCGear InternalInvoluteGear** command creates an internal involute gear wheel with spur gearing by default that can also be transformed into a helical gearing or a double helical gearing.

Internal involute gears from left to right: Spur gearing, helical gearing, double helical gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Internal Involute Gear button in the toolbar.
  - Select the **Gear →  Internal Involute Gear** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear InternalInvoluteGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**numpoints** (`Integer`): Default is `6`. Change of the involute profile. Changing the value can lead to unexpected results.

base

- Data**gear** (`PythonObject`): Python gear object.
- Data**height** (`Length`): Default is `5 mm`. Value of the gear width.
- Data**module** (`Length`): Default is `1 mm`. Module is the ratio of the reference diameter of the gear divided by the number of teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth (see Notes).
- Data**thickness** (`Length`): Default is `5 mm`. Thickness of the uncut outer part of the gear.

computed

- Data**addendum_diameter** (`Length`): Default is `17 mm`. Inside diameter, measured at the addendum (the tip of the teeth).
- Data**angular_backlash** (`Angle`): (read-only) The angle by which this gear can turn without moving the mating gear.
- Data**outside_diameter** (`Length`): (read-only) Outside diameter.
- Data**pitch_diameter** (`Length`): (read-only) Working pitch diameter.
- Data**root_diaeter** (`Length`): (read-only) Root diameter, measured at the foot of the teeth.
- Data**transverse_pitch** (`Length`): (read-only) Pitch in the plane of rotation.

fillets

- Data**head_fillet** (`Float`): Default is `0 mm`.
- Data**root_fillet** (`Float`): Default is `0 mm`.

helical

- Data**double_helix** (`Bool`): Default is `false`, `true` creates a double helix gear (see Notes).
- Data**helix_angle** (`Angle`): Default is `0°`. With the helix angle β a helical gear is created – positive value → rotation direction right, negative value → rotation direction left (see Notes).
- Data**properties_from_tool** (`Bool`): Default is `false`. If `true` and Data**beta** is not zero, gear parameters are recomputed internally for the rotated gear.

involute

- Data**pressure_angle** (`Angle`): Default is `20°` (see Notes).
- Data**shift** (`Float`): Default is `0`. Generates a positive and negative profile shift (see Notes).

precision

- Data**simple** (`Bool`): Default is `false`, `true` generates a simplified display (without teeth and only a cylinder in pitch diameter).

tolerance

- Data**backlash** (`Length`): Default is `0 mm`. Backlash, also called lash or play, is the distance between the teeth at a gear pair.
- Data**clearance** (`Float`): Default is `0.25` (see Notes).
- Data**head** (`Float`): Default is `-0.4 mm`. This value is used to change the tooth height.
- Data**reversed_backlash** (`Bool`): `true` backlash decrease or `false` (default) backlash increase (see Notes).

version

- Data**version** (`String`):

## Notes

See FCGear InvoluteGear.

## Useful formulas

See FCGear InvoluteGear.

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateInternalInvoluteGear.create()
gear.num_teeth = 20
gear.helix_angle = 20
gear.height = 10
gear.double_helix = True
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

InvoluteGear InvoluteRack Gear
