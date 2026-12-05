# FCGear InvoluteRack
<!-- source: https://wiki.freecad.org/FCGear_InvoluteRack | version: 26.3 | category: User_Documentation -->

InternalInvoluteGear CycloidGear Gear

| FCGear InvoluteRack |
| Menu location |
|---|
| Gear → Involute Rack |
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

The **FCGear InvoluteRack** command creates an involute gear rack with spur gearing by default that can also be transformed into a helical gearing or a double helical gearing.

Gear racks are used to convert a rotary motion into a linear motion or vice versa. The following examples show the different applications:

- A rack with gear on at a retaining weir.
- Various rack systems of rack-and-pinion railways.
- Rack and pinion steering in a vehicle.
- Rack and pinion winch as mechanical hoist (e.g. car jack).
- Pneumatic rack and pinion drives used to control valves in pipeline transport.

Involute racks from left to right: Spur gearing, helical gearing, double helical gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Involute Rack button in the toolbar.
  - Select the **Gear →  Involute Rack** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear InvoluteRack object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

base

- Data**add_endings** (`Bool`): If `true` (default), then the total length of the rack is teeth * pitch. If `false`, then the rack starts with a tooth-flank.
- Data**height** (`Length`): Default is `5 mm`. Value of the rack width.
- Data**module** (`Length`): Default is `1 mm`. The module multiplied by Pi equals the pitch, the distance between corresponding points on adjacent teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**rack** (`PythonObject`): Python gear object.
- Data**thickness** (`Length`): Default is `5`. Height from the tooth root to the lower side of the rod.

computed

- Data**transverse_pitch** (`Length`): (read-only) Pitch in the transverse plane (see Notes).

fillets

- Data**head_fillet** (`Float`): Default is `0 mm`.
- Data**root_fillet** (`Float`): Default is `0 mm`.

helical

- Data**double_helix** (`Bool`): Default is `false`, `true` creates a double helix rack (see Notes).
- Data**helix_angle** (`Angle`): Default is `0°`. With the helix angle β a helical rack is created – positive value → rotation direction right, negative value → rotation direction left.
- Data**properties_from_tool** (`Bool`): Default is `false`. If `true` and Data**helix_angle** is not zero, gear parameters are recomputed internally for the rotated gear.

involute

- Data**pressure_angle** (`Angle`): Default is `20°` (see Notes).

precision

- Data**simplified** (`Bool`): Default is `false`, `true` generates a simplified display (without teeth).

tolerance

- Data**clearance** (`Float`): Default is `0.25` (see Notes).
- Data**head** (`Float`): Default is `0`. This value is used to change the tooth height.

version

- Data**version** (`String`):

## Notes

- Data**helix_angle** (*beta*, β): Changing the helix angle does not change the pitch pitch, or more precise the transverse pitch (pt) since the Data**module** property represents the transverse module (mt) unless the Data**properties_from_tool** property is `true`. In that case it represents the normal module (mn), that has to be divided by cos(β) and thus enlarged to give the transverse module (mt) needed to calculate the Data**transverse_pitch** property (pt).

  - Spur rack: β=0∘, cos⁡(β)=1 and mt=mn
  - Helical rack: β>0∘, cos⁡(β)<1 and mt=mncos⁡(β)
  - pt=mt⋅π=mncos⁡(β)⋅π

- Data**transverse_pitch** (pt): The transverse pitch is the transverse module (mt) multiplied by pi: pt=mt⋅π

  - The transverse pitch multiplied by the number of teeth (z) gives the length (l) of the rack: l=pt⋅z

- Data**clearance** (c): At a gear pair, clearance is the distance between the tooth tip of the first gear and the tooth root of the second gear.
- Data**double_helix**: Activates double helical gearing if the Data**helix_angle** property is larger than 0 (β>0∘).

- Data**module** (m): Using ISO (International Organization for Standardization) guidelines, Module size is designated as the unit representing gear tooth-sizes.

  - The module multiplied by Pi (π) defines the pitch (p), the distance between corresponding points of adjacent teeth: p=m⋅π

- Data**pressure_angle** (α): Only change the parameter, if sufficient knowledge of the gear geometry is available.

## Useful formulas

See FCGear InvoluteGear.

## Scripting

Use the power of python to automate your gear modeling:

```
import FreeCAD as App
import freecad.gears.commands
gear = freecad.gears.commands.CreateInvoluteRack.create()
gear.teeth = 20
gear.beta = 20
gear.height = 10
gear.double_helix = True
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

InternalInvoluteGear CycloidGear Gear
