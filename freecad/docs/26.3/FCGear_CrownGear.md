# FCGear CrownGear
<!-- source: https://wiki.freecad.org/FCGear_CrownGear | version: 26.3 | category: User_Documentation -->

BevelGear WormGear Gear

| FCGear CrownGear |
| Menu location |
|---|
| Gear → Crown Gear |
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
| FCGear InvoluteGear |
|  |

## Description

The **FCGear CrownGear** command creates a crown gear wheel that also takes the size of the matching pinion into account.

The crown wheel resembles a ring-shaped curved rack. The pressure angle decreases continuously from the outer to the inner diameter. Thus, the variable peripheral speed at the crown wheel is compensated against the constant peripheral speed of the pinion. The pointed outer teeth and the steep tooth flanks on the inner diameter limit the usable tooth width. Crown gears achieve similar efficiencies as spur gears. One crown gear can drive several pinions.

Known field of application of crown gears:

- Rear axle drives for cars and motorcycles
- Swivel mechanism for operating tables
- Angular milling heads
- Powered tool systems with multiple pinions and a crown gear

Above: Crown gear

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Crown Gear button in the toolbar.
  - Select the **Gear →  Crown Gear** option from the menu.

3. The crown gear is displayed without teeth by default. (introduced in 0.21)
4. Change the gear parameters to the required conditions (see Properties).
5. Set the Data**preview_mode** property to `false` to display the teeth (see Notes).

## Properties

See also: Property View.

An FCGear CrownGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**num_profiles** (`Integer`): Default is `4`. Number of profiles used for loft.
- Data**preview_mode** (`Bool`): Default is `true`.

base

- Data**height** (`Length`): Default is `2 mm`. Value for the tooth width.
- Data**module** (`Length`): Default is `1 mm`. Module is the ratio of the reference diameter of the gear divided by the number of teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**other_teeth** (`Integer`): Default is `15`. Number of teeth of the construction gear (pinion) (see Notes).
- Data**thickness** (`Length`): Default is `5 mm`. Height from the tip of tooth to the lower side of the crown wheel.

involute

- Data**pressure_angle** (`Angle`): Default is `20°` (see Notes).

version

- Data**version** (`String`):

## Notes

- The Data**preview_mode** property is set to `true` by default and when the gear is created you'll find this message in the report view:
: *Gear module: Crown gear created, preview_mode = true for improved performance. Set preview_mode property to false when ready to cut teeth.*
- Data**module** (m): Using ISO (International Organization for Standardization) guidelines, Module size is designated as the unit representing gear tooth-sizes.

  - The module multiplied by the number of teeth (z) defines the pitch circle diameter (d): d=m⋅z
  - The module multiplied by Pi (π) defines the pitch (p), the arc distance on the pitch circle between corresponding points of adjacent teeth: p=m⋅π

- Data**other_teeth**: Several pinions with the same number of teeth only can be used on one crown wheel.
- Data**pressure_angle**: Only change the parameter, if sufficient knowledge of the gear geometry is available.
- The geometry of the crown gear is primarily determined by the spur pinion geometry according to its number of teeth (thus represented by the Data**other_teeth** property).
- A matching spur gear can be created with Involute Gear. Its Data**num_teeth** value must equal this crown gear's Data**other_teeth** value.
- Adjustments for optimal running characteristics can be made with the parameters of involute gear.

## Crown and spur gear set overview

- (1) Spur gear
- (2) Crown gear
- (3) Tooth width
- (4) Inner diameter
- (5) Outer diameter

## Useful formulas

Basic formulas common to standard crown gears | Symbol | Term | Formula | FCGear Parameter |
|---|---|---|---|
| m | *Module* | - | module |
| z | *Number of Teeth* | - | num_teeth |
| b | *Width of Teeth* | - | height |
| p | *Pitch* | p=m⋅π | - |
| d | *Inner, or Pitch Diameter* | d=z⋅m | - |
| da | *Outer Diameter* | da=d+2⋅b | - |

**Inner diameter (4)**

- *inner diameter* = *module (spur gear)* * *teeth (crown gear)* * *cos pressure_paramter (pinion)* : *cos pressure_parameter (crown gear)*
: (Editor note: Can someone confirm the formula above? Pressure_parameter seems to be the pressure angle which should be identical for paired gears (as well as the module) and so the last two parameters can be reduced reduced to 1 giving the formula in the table)

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateCrownGear.create()
gear.num_teeth = 20
gear.other_teeth = 15
gear.height = 3
gear.preview_mode = False
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

BevelGear WormGear Gear
