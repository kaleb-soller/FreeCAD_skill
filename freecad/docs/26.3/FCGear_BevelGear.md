# FCGear BevelGear
<!-- source: https://wiki.freecad.org/FCGear_BevelGear | version: 26.3 | category: User_Documentation -->

CycloidRack CrownGear Gear

| FCGear BevelGear |
| Menu location |
|---|
| Gear → Bevel Gear |
| Workbenches |
|---|
| Gear |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| v0.16 |
| See also |
|---|
| *None* |
|  |

## Description

The **FCGear BevelGear** command creates a basic bevel gear, a solid object that needs to be trimmed to the correct final shape in following steps.

Partly because of the noise they generate, bevel gears are not used as often as other types of gear. But they are still used in certain sectors, such as food packaging and canned food, lawn and garden equipment, machines such as drills and mills, compression systems for the gas and oil market and flow control valves.

Spiral bevel gears have curved teeth to provide softer engagement and greater tooth to tooth contact compared to a straight bevel gear. This reduces the vibration and noise. They can be used at high speeds and are typically used in motorcycle and bicycle transmissions.

From left to right: Spur gearing, spiral gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Bevel Gear button in the toolbar.
  - Select the **Gear →  Bevel Gear** option from the menu.

3. A BevelGear object is created according to the default settings.
4. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear BevelGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

base

- Data**gear** (`PythonObject`): Python gear object.
- Data**height** (`Length`): Default is `5`. Value of the bevel gear width, measured from the pitch circle.
- Data**module** (`Length`): Default is `1`. Module is the ratio of the pitch diameter of the gear divided by the number of teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth.
- Data**reset_origin** (`Bool`): If `true` (default) the origin of the gear is at the center of the pitch circle (bottom of the gear) (see Notes).
: If `false` the origin of the gear is at the tip of the pitch cone.

computed

- Data**angular_backlash** (`Angle`): (read-only)
- Data**dw** (`Length`): (read-only) Working pitch diameter.

helical

- Data**beta** (`Angle`): Default is `0°`. With the helix angle β a helical bevel gear is created – positive value → rotation direction right, negative value → rotation direction left.

involute

- Data**pitch_angle** (`Angle`): Default is `45°`. Taper angle of the pitch cone.

involute_parameter

- Data**pressure_angle** (`Angle`): Default is `20°` (see Notes).

precision

- Data**numpoints** (`Integer`): Default is `6`. Change of the involute profile. Changing the value can lead to unexpected results.

tolerance

- Data**backlash** (`Length`): Default is `0`. Backlash, also called lash or play, is the distance between the teeth at a gear pair.
- Data**clearance** (`Float`): Default is `0.1` (see Notes).

version

- Data**version** (`String`):

## Notes

- Bevel gears are quite complex, because their properties not only depend on the gear ratio but also on the angle between the gear axes. The default bevel gear is built for perpendicular axes and a 1:1 ratio (this is called a miter gear).
- Data**pitch angle** (δ): The taper angle of the pitch cone is half the angle between gear axes for a 1:1 ratio, that is 45° for perpendicular axes. Pitch angles for other combinations of ratio and angles between axes can be determined geometrically within a sketch.
- Data**clearance** (c): At a gear pair, clearance is the distance between the tooth tip of the first gear and the tooth root of the second gear.
- Data**module** (m): Using ISO (International Organization for Standardization) guidelines, Module size is designated as the unit representing gear tooth-sizes.

  - The module multiplied by the number of teeth (z) defines the pitch circle diameter (d): d=m⋅z
  - The module multiplied by Pi (π) defines the pitch (p), the arc distance on the pitch circle between corresponding points of adjacent teeth: p=m⋅π

- Data**pressure_angle** (α): Only change the parameter, if sufficient knowledge of the gear geometry is available.
- Data**reset_origin**: It is recommended to set the parameter to `false` to have the origin of the gear at the tip of the pitch cone. This way we can extend the bevel gear beyond the pitch circle plane using the module property.
- The weak point of this tool is that it builds the geometry from the pitch diameter towards the tip and ignores the fact that there is also geometry in the opposite direction, the back cone. That is why we have to determine the cross-section of the gear at the pitch circle belonging to our chosen module to define cutting geometry and then use an extended (scaled from the tip) bevel gear to be cut. (see Data**reset_origin** above)
: Extending only works for bevel gears with spur gearing since altering the module property moves the pitch circle along the gear axis. The helical angle of a spiral gearing is defined at the pitch circle and so a spiral gearing would be shifted out of place this way.

## Useful formulas

Basic formulas common to standard bevel gear pairs | Symbol | Term | Formula 1 This Gear | Formula 2 Other Gear |
|---|---|---|---|
| m | *Module* | - | - |
| z | *Number of Teeth* | - | - |
| Σ | *Shaft Angle* | - | - |
| u | *Gear Ratio* | u1=z2z1 | u2=z1z2=1u1 |
| δ | *Pitch Cone Angle* | δ1=arctan⁡(sin⁡(Σ)u1+cos⁡(Σ)) | δ2=arctan⁡(sin⁡(Σ)u2+cos⁡(Σ)) |
| Re | *Cone Distance* | Re=z1⋅m2⋅sin⁡(δ1) | Re=z2⋅m2⋅sin⁡(δ2) |
| ϑa | *Addendum Angle* | ϑa=arctan⁡(mRe) | ϑa=arctan⁡(mRe) |
| c | *Clearance* | 0.1≤c≤0.3 | 0.1≤c≤0.3 |
| ϑf | *Dedendum Angle* | ϑf=arctan⁡(m+cRe) | ϑf=arctan⁡(m+cRe) |
| δa | *Face Angle* | δa1=δ1+ϑa | δa2=δ2+ϑa |
| δf | *Root Angle* | δf1=δ1−ϑf | δf2=δ2−ϑf |
| δs | *Back Cone Angle* | δs1=90∘−δ1 | δs2=90∘−δ2 |

Basic formulas common to standard bevel gears | Symbol | Term | Formula | FCGear Parameter |
|---|---|---|---|
| m | *Module* | - | module |
| z | *Number of Teeth* | - | num_teeth |
| δ | *Pitch Cone Angle* | - | pitch_angle |
| p | *Pitch* | p=m⋅π | - |
| d | *Pitch Diameter* | d=z⋅m | dw |
| da | *Addendum Diameter* | da=d+2⋅m⋅cos⁡(δ) | - |
| Re | *Cone Distance* | Re=d2⋅sin⁡(δ)=z⋅m2⋅sin⁡(δ) | - |
| b | *Width of Teeth* | b≤Re3 | - |
| ha | *Addendum* | ha=m | - |
| hf | *Dedendum* | hf=m+c | - |
| h | *Tooth Height* or *Tooth Depth* | h=ha+hf=2⋅m+c | - |

- Pitch diameter AKA reference diameter
- Face angle AKA tip angle
- Pitch cone angle AKA reference cone angle
- Shaft angle AKA axis angle

Substantive reference cone angle [TECH.]

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateBevelGear.create()
gear.num_teeth = 20
gear.beta = 20
gear.height = 5
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

CycloidRack CrownGear Gear
