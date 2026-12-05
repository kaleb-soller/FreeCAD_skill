# FCGear CycloidGear
<!-- source: https://wiki.freecad.org/FCGear_CycloidGear | version: 26.3 | category: User_Documentation -->

InvoluteRack CycloidRack Gear

| FCGear CycloidGear |
| Menu location |
|---|
| Gear → Cycloid Gear |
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

The **FCGear CycloidGear** command creates a cycloidal gear wheel with spur gearing by default that can also be transformed into a helical gearing or a double helical gearing.

Cycloidal gears are very sensitive to an inaccurate adjustment of the centre distance, which then leads to a change in the transmission ratio. For these reasons, cycloidal gears are hardly found in mechanical engineering but are only used in special cases such as in the watch industry, for roots type blowers or for the drive of gear racks.

From left to right: Spur gearing, helical gearing, double helical gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Cycloid Gear button in the toolbar.
  - Select the **Gear →  Cycloid Gear** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear CycloidGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**numpoints** (`Integer`): Default is `15`. Change of the involute profile. Changing the value can lead to unexpected results.

base

- Data**gear** (`PythonObject`): Python gear object.
- Data**height** (`Length`): Default is `5 mm`. Value of the gear width.
- Data**module** (`Length`): Default is `1 mm`. Module is the ratio of the reference diameter of the gear divided by the number of teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.

computed

- Data**angular_backlash** (`Angle`): (read-only)
- Data**pitch_diameter** (`Length`): (read-only) Working pitch diameter.

cycloid

- Data**inner_diameter** (`Float`): (read-only) Diameter of the rolling circle of hypocycloid, normalized by the Data**module** (see Notes).
- Data**outer_diameter** (`Float`): Default is `7.5`. Diameter of the rolling circle of epicycloid, normalized by the Data**module** (see Notes).

fillets

- Data**head_fillet** (`Float`): Default is `0 mm`.
- Data**root_fillet** (`Float`): Default is `0 mm`.

helical

- Data**double_helix** (`Bool`): Default is `false`, `true` creates a double helix gear (see Notes).
- Data**helix_angle** (`Angle`): Default is `0°`. With the helix angle β a helical gear is created – positive value → rotation direction right, negative value → rotation direction left.

tolerance

- Data**backlash** (`Length`): Default is `0`. Backlash, also called lash or play, is the distance between the teeth at a gear pair.

- Data**clearance** (`Float`): Default is `0.25` (see Notes).
- Data**head** (`Float`): Default is `0`. Additional length of the tip of the teeth, normalized by the Data**module**.

version

- Data**version** (`String`):

## Notes

- Cycloidal gears must always be specially matched to each other and can generally not be exchanged at will: In a gear pair, the value of *inner_diameter* on one gear must equal the *outer_diameter* on the other, and vice versa. See also the information in *Properties cycloid parameter view* below.
- Data**clearance** (c): At a gear pair, clearance is the distance between the tooth tip of the first gear and the tooth root of the second gear.
- Data**double_helix**: Activates double helical gearing if the Data**helix_angle** property is larger than 0 (β>0∘).
- Data**module** (m): Using ISO (International Organization for Standardization) guidelines, Module size is designated as the unit representing gear tooth-sizes.

  - The module multiplied by the number of teeth (z) defines the pitch circle diameter (d): d=m⋅z
  - The module multiplied by Pi (π) defines the pitch (p), the arc distance on the pitch circle between corresponding points of adjacent teeth: p=m⋅π

## Special cases

### Straight line as hypocycloid

To obtain a straight line, directly towards the center, as hypocycloid, use the following expression for the Data**inner_diameter**: `num_teeth / 2`. Such a tooth form is often found in historical clockworks and thus called "clock toothing". A larger Data**clearance** makes the effect even more visible.

### Full hypocycloid/epicycloid as tooth

To obtain a gear made of complete hypocycloid and epicycloid curves use the following expressions:

- Data**inner_diameter**: `0.5`
- Data**outer_diameter**: `inner_diameter`
- Data**clearance**: `-1 + inner_diameter - 1e-06`
- Data**head**: `-1 + outer_diameter - 1e-06`

The reference diameter is *d = m * z*, with *m* being the Data**module** and *z* being the Data**num_teeth**. For a complete hypocycloid, the rolling diameter has to be *d_i = d / (z*2) = m*z / (z*2)*. And if we now normalize this by the module, we get *d_in = m*z / (z*2) / m = 1 / 2*.

Now the cycloids' rolling circle diameters have to match the gear's addedum/dedendum. The addendum, i.e. the tooth length above the reference circle, is 1 + Data**head**. The dedendum, i.e. the tooth length below the reference circle, is 1 + Data**clearance**. Both are normalized by the module, thus we need a head/clearance value of *1 - d_in*. The additional explicit tolerance value (`1e-6` in the expressions above) is required to overcome coincidence issues.

Such "gears" allow the the number of teeth to be as low as *two* and are used as rotary vanes in pumps or compressors (cf. Roots-type Supercharger).

### Infinitely large epicycloid

If the radius of the epicycloid's rolling circle becomes infinitely large, it becomes a rolling straight line. Such a degenerated epicycloid is called involute. Gears with such a tooth form are handled by the involute gear command. It is by far the most common tooth form Today.

## Useful formulas

See Gear InvoluteGear.

## Properties cycloid parameter view

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateCycloidGear.create()
gear.num_teeth = 20
gear.helix_angle = 20
gear.height = 10
gear.double_helix = True
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

InvoluteRack CycloidRack Gear
