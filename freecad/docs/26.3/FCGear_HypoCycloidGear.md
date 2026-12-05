# FCGear HypoCycloidGear
<!-- source: https://wiki.freecad.org/FCGear_HypoCycloidGear | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. LanternGear GearConnector Gear

| FCGear HypoCycloidGear |
| Menu location |
|---|
| Gear → HypoCycloid Gear |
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
| *None* |
|  |

## Description

The **FCGear HypoCycloid Gear** command creates two splined cam disks and a set of rollers that stay in touch with the disks' outer surfaces while moving.

Left: Hypocycloid gear. Right: Gear and transparently displayed also provided reversed gear and set of rollers

```
Please provide a short description what can be achieved using such a gear train.

```

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the HypoCycloid Gear button in the toolbar.
  - Select the **Gear →  HypoCycloid Gear** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear HypoCycloidGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Disks

- Data**disk-height** (`Length`): Default is `10 mm`. Height.
- Data**show_disk0** (`Bool`): Default is `true`. Show main cam disc.
- Data**show_disk1** (`Bool`): Default is `true`. Show another reversed cam disk om top.

Pins

- Data**center_pins** (`Bool`): Default is `true`. Center pin Z axis to generated disks.
- Data**pin-height** (`Length`): Default is `20 mm`. Height.
- Data**show_pins** (`Bool`): Default is `true`. Create pins in place.

gear_parameter

- Data**eccentricity** (`Float`): Default is `1.5`. Eccentricity.
- Data**hole_radius** (`Length`): Default is `30 mm`. Center hole's radius.
- Data**pin_circle_radius** (`Length`): Default is `66 mm`. Pin ball circle radius (overrides Tooth Pitch).
- Data**pressure_angle_lim** (`Angle`): Default is `50°`. Pressure angle limit.
- Data**pressure_angle_offset** (`Float`): Default is `0.01`. Offest in pressure angle.
- Data**roller_diameter** (`Float`): Default is `3.0`. Roller diameter.
- Data**segment_count** (`Integer`): Default is `42`. Number of points used for spline interpolation.
- Data**teeth_number** (`Integer`): Default is `42`.. Number of teeth in cam.

version

- Data**version** (`String`): Default is `1.3.0`. freecad.gears-version

## Notes

The default gear(s) are displayed like this:

To display the cam disks and the set of rollers (pins) in different colours, we need three identical HypocycloidGear objects. Their visibility can be toggled:

- Data**show_disk0** (`Bool`) for the main cam disk.
- Data**show_disk1** (`Bool`) for a reversed cam disk on top.
- Data**show_pins** (`Bool`) for the set of pins.

Left: HypocycloidGear objects as created. Right: Objects repositioned to get a better view on each object

## Scripting
LanternGear GearConnector Gear
