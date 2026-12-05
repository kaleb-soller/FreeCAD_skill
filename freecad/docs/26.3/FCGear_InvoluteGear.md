# FCGear InvoluteGear
<!-- source: https://wiki.freecad.org/FCGear_InvoluteGear | version: 26.3 | category: User_Documentation -->

InternalInvoluteGear Gear

| FCGear InvoluteGear |
| Menu location |
|---|
| Gear → Involute Gear |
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
| FCGear CycloideGear |
|  |

## Description

The **FCGear InvoluteGear** command creates an involute gear wheel with spur gearing by default that can also be transformed into a helical gearing or a double helical gearing.

Due to the favourable meshing ratio and the relatively simple production, involute gearing is the most common tooth form in mechanical engineering. Gear wheels can be found wherever movement and force are to be transferred from one part to another. For example, they can be found in machines, cars, watches or household appliances. The movement is often transferred directly from one gear wheel to the other, but sometimes also via a chain. In addition, the direction of rotation can be changed. It is also possible to change a radial movement into a linear one via an involute rack.

From left to right: Spur gearing, helical gearing, double helical gearing

## Usage

1. Switch to the Gear Workbench.
2. There are several ways to invoke the command:

  - Press the Involute Gear button in the toolbar.
  - Select the **Gear →  Involute Gear** option from the menu.

3. Change the gear parameter to the required conditions (see Properties).

## Properties

See also: Property View.

An FCGear InvoluteGear object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**numpoints** (`Integer`): Default is `20`. Change of the involute profile. Changing the value can lead to unexpected results.
- Data**simple** (`Bool`): Default is `false`, `true` generates a simplified display (without teeth and only a cylinder in pitch diameter).

base

- Data**gear** (`PythonObject`): Python gear object.
- Data**height** (`Length`): Default is `5 mm`. Value of the gear width.
- Data**module** (`Length`): Default is `1 mm`. Module is the ratio of the reference diameter of the gear divided by the number of teeth (see Notes).
- Data**num_teeth** (`Integer`): Default is `15`. Number of teeth (see Notes).

computed

- Data**addendum_diameter** (`Length`): Default is `17 mm`. Outside diameter, measured at the addendum (the tip of the teeth).
- Data**angular_backlash** (`Angle`): (read-only) The angle by which this gear can turn without moving the mating gear.
- Data**pitch_diameter** (`Length`): Default is `15 mm`. The pitch diameter.
- Data**root_diameter** (`Length`): (read-only) The root diameter, measured at the foot of the teeth.
- Data**transverse_pitch** (`Length`): Default is `3.14 mm`. The transverse pitch.
- Data**traverse_module** (`Length`): Default is `1 mm`. The traverse module of the generated gear.

fillets

- Data**head_fillet** (`Float`): Default is `0 mm`. A fillet for the tooth-head.
- Data**root_fillet** (`Float`): Default is `0 mm`. A fillet for the tooth-root.
- Data**undercut** (`Bool`): Default is `false`, `true` changes the profile of the tooth root (see Notes).

helical

- Data**double_helix** (`Bool`): Default is `false`, `true` creates a double helix gear (see Notes).
- Data**helix_angle** (`Angle`): Default is `0°`. With the helix angle β a helical gear is created – positive value → rotation direction right, negative value → rotation direction left (see Notes).
- Data**properties_from_tool** (`Bool`): Default is `false`. If `true` and Data**helix_angle** is not zero, gear parameters are recomputed internally for the rotated gear.

hole

- Data**Axle_hole** (`Bool`): Default is `false`. `true` enables a central hole for an axle.
- Data**Axle_holesize** (`Length`): Default is `10 mm`. Diameter of the hole for an axle.
- Data**offset_hole** (`Bool`): Default is `false`, `true` enables an offset hole.
- Data**offset_holeoffset** (`Length`): Default is `10 mm`. The offset of the offset hole.
- Data**offset_holesize** (`Length`): Default is `10 mm`. The diameter of the offset hole.

involute

- Data**pressure_angle** (`Angle`): Default is `20°` (see Notes).
- Data**shift** (`Float`): Default is `0`. Generates a positive and negative profile shift (see Notes).

tolerance

- Data**backlash** (`Length`): Default is `0`. Backlash, also called lash or play, is the distance between the teeth at a gear pair.
- Data**clearance** (`Float`): Default is `0.25` (see Notes).
- Data**head** (`Float`): Default is `0`. This value is used to change the tooth height.
- Data**reversed_backlash** (`Bool`): `true` backlash decrease or `false` (default) backlash increase see Notes).

version

- Data**version** (`String`):

## Notes

- Data**helix_angle** (*beta*, β): Changing the helix angle does not change the pitch diameter, or more precise the transverse pitch diameter (dt) since the Data**module** property represents the transverse module (mt) unless the Data**properties_from_tool** property is `true`. In that case it represents the normal module (mn), and all properties depending on the transverse module in the **computed** group will be divided by cos β and thus enlarged.

  - Spur gear: β=0∘, cos⁡(β)=1 and mt=mn
  - Helical gear: β>0∘, cos⁡(β)<1 and mt=mncos⁡(β)
  - dt=z⋅mt=z⋅mncos⁡(β)

: However, a helix angle of less than 10° has hardly any advantages over straight teeth.
- Data**clearance** (c): At a gear pair, clearance is the distance between the tooth tip of the first gear and the tooth root of the second gear.
- Data**double_helix**: Activates double helical gearing if the Data**helix_angle** property is larger than 0 (β>0∘).
- Data**module** (m): Using ISO (International Organization for Standardization) guidelines, Module size is designated as the unit representing gear tooth-sizes.

  - The module multiplied by the number of teeth (z) defines the pitch circle diameter (d): d=m⋅z
  - The module multiplied by Pi (π) defines the pitch (p), the arc distance on the pitch circle between corresponding points of adjacent teeth: p=m⋅π

- Data**shift**: Profile shift is not merely used to prevent undercut. It can be used to adjust center distance between two gears. If a positive correction is applied, such as to prevent undercut in a pinion, the tooth thickness at top is thinner.
- Data**num_teeth** (*number of teeth*, z): If the number of teeth is changed, the pitch diameter (d) also changes.
- Data**undercut**: Undercut is used when the number of teeth of a gear is too small. Otherwise the mating gear will cut into the tooth root. The undercut not only weakens the tooth with a wasp-like waist, but also removes some of the useful involute adjacent to the base circle.
- Data**pressure_angle** (α): 20° is a standard value here. The pressure angle is defined as the angle between the line-of-action (common tangent to the base circles) and a perpendicular to the line-of-centers. Thus, for standard gears, 14.5° pressure angle gears have base circles much nearer to the roots of teeth than 20° gears. It is for this reason that 14.5° gears encounter greater undercutting problems than 20° gears. Important: the pressure angle changes with a profile shift. Only change the parameter, if sufficient knowledge of the gear geometry is available.
- Data**reversed_backlash**: If there are several gears, pay attention to which gear the parameter is set for.

## Limitations

A 2D tooth profile, obtained by setting the Data**height** to zero, cannot be used with features requiring a 2D shape. For example PartDesign Pad and PartDesign AdditiveHelix features do not accept such a profile as base. For technical details, please refer to the related issue on GitHub.

## Useful formulas

### Standard Spur Gears

Here “standard” refers to those spur gears with no profile shift coefficient (x).

Basic formulas common to internal and external standard spur gears | Symbol | Term | Formula | FCGear Parameter |
|---|---|---|---|
| m | *Module* | - | module |
| z | *Number of Teeth* | - | num_teeth |
| α | *Pressure Angle* | Typically, α=20∘ | pressure_angle |
| d | *Reference Diameter* or *Pitch Diameter* | d=z⋅m | pitch_diameter |
| ha* | *Addendum Coefficient* | Typically, ha*=1 | ha*=1+head |
| hf* | *Dedendum Coefficient* | Typically, hf*=1.25 | hf*=1+clearance |
| ha | *Addendum* | ha=ha*⋅m | - |
| hf | *Dedendum* | hf=hf*⋅m | - |
| h | *Tooth Height* or *Tooth Depth* | h=ha+hf Typically, h=2.25⋅m | - |
| x | *Profile Shift Coefficient* | For standard gears, x=0 | shift |

Basic formulas specific to external standard spur gears | Symbol | Term | Formula |
|---|---|---|
| da | *Tip Diameter* | da=d+2⋅ha Typically, da=(z+2)⋅m |
| df | *Root Diameter* | df=d−2⋅hf Typically, df=(z−2.5)⋅m |

Basic formulas specific to internal standard spur gears | Symbol | Term | Formula |
|---|---|---|
| da | *Tip Diameter* | da=d−2⋅ha Typically, da=(z−2)⋅m |
| df | *Root Diameter* | df=d+2⋅hf Typically, df=(z+2.5)⋅m |

Basic formulas specific for a pair of external standard spur gears | Symbol | Term | Formula |
|---|---|---|
| a | *Center Distance* | a=d1+d22 |
| c | *Tip and Root Clearance* | c1=hf2−ha1 c2=hf1−ha2 Typically, c=0.25⋅m |

### Standard Helical Gears

As above with no profile shifting but the helix angle (β) is taken into account.

Helical and double helical gearing | Symbol | Term | Formula |
|---|---|---|
| mt | *Transverse Module* | mt=mncos⁡(β) |
| mn | *Normal Module* | mn=mt⋅cos⁡(β) |
| pt | *Transverse Pitch* | pt=π⋅mt=π⋅mncos⁡(β) |
| pn | *Normal Pitch* | pn=π⋅mn=π⋅mt⋅cos⁡(β) |
| d | *Pitch Diameter* | d=z⋅mt=z⋅mncos⁡(β) |

- Addendum and dedendum are also controlled by the normal module.
- It depends on the Data**properties_from_tool** property if the Data**module** property is used as normal module or transverse module.

## Scripting

Use the power of Python to automate your gear modeling:

```
import FreeCAD as App
import FreeCADGui as Gui
import freecad.gears.commands
gear = freecad.gears.commands.CreateInvoluteGear.create()
gear.num_teeth = 20
gear.helix_angle = 20
gear.height = 10
gear.double_helix = True
App.ActiveDocument.recompute()
Gui.SendMsgToActiveView("ViewFit")

```

InternalInvoluteGear Gear
