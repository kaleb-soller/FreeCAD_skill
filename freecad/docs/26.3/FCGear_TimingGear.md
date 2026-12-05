# FCGear TimingGear
<!-- source: https://wiki.freecad.org/FCGear_TimingGear | version: 26.3 | category: User_Documentation -->

TimingGearT LanternGear Gear

| FCGear TimingGear |
| Menu location |
|---|
| Gear → Timing Gear |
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
| FCGear TimingGearT |
|  |

## Description

The **FCGear TimingGear** command creates a timing gear.

The purpose of timing gears is to allow the camshaft and crankshaft to turn the timing chain. The crankshaft turns to move pistons up and down inside the cylinders. The camshaft turns to allow intake and exhaust valves on the cylinders to open and close. These components are important for proper engine timing.

Timing gears are connected to a timing belt or timing chain.

Above: Timing gear

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Timing Gear button in the toolbar.
  - Select the **Gear →  Timing Gear** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear TimingGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

base

- Data**height** (`Length`): Default is `5 mm`. Value of the gear width.
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**type** (`Enumeration`): Default is `gt2`. Type of timing gear – profile pitch for timing belts (see Notes).

computed

- Data**h** (`Length`): (read-only) Radial height of teeth.
- Data**offset** (`Length`): (read-only) X-Offset of second arc mid-point.
- Data**pitch** (`Length`): (read-only) Pitch of gear.
- Data**r0** (`Length`): (read-only) Radius of first arc.
- Data**r1** (`Length`): (read-only) Radius of second arc.
- Data**rs** (`Length`): (read-only) Radius of third arc.
- Data**u** (`Length`): (read-only) Radial difference between pitch … diameter and head of gear.

version

- Data**version** (`String`):

## Notes

- Data**type**: The pitch of timing belts (distance from tooth centre to tooth centre of consecutive teeth) is specified in types. GT2 has a pitch of 2 mm, GT3 a pitch of 3 mm, GT5 a pitch of 5 mm etc.

## Useful formulas

| Symbol | Term | Formula |
|---|---|---|
| p | *Pitch* | p=π⋅m |
| d | *Pitch Diameter* | d=z⋅m |
| da | *Addendum Diameter* | da=d+2⋅m |
|  |  | For given pitch diameters (d): |
| l | *Belt Length* | l=2⋅a+π⋅(d1+d2)2+(d1−d2)24⋅a |
| a | *Axle Base* | a=l4−π8⋅(d1+d2)+(l4−π8⋅(d1+d2))2−18⋅(d1−d2)2 |
|  |  | For given pitch (p) and numbers of teeth (z): |
| l | *Belt Length* | l=2⋅a+p2⋅(z1+z2)+p2π2⋅(z1−z2)24⋅a |
| a | *Axle Base* | a=l4−p8⋅(z1+z2)+14⋅(l−p2⋅(z1+z2))2−2⋅p2π2⋅(z1−z2)2 |

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateTimingGear.create()
gear.num_teeth = 12
gear.height = 5
gear.type = "gt5"
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

TimingGearT LanternGear Gear
