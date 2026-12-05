# FCGear PlanetaryGear
<!-- source: https://wiki.freecad.org/FCGear_PlanetaryGear | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. GearConnector Gear

| FCGear PlanetaryGear |
| Menu location |
|---|
| Gear → Planetary Gear Assembly |
| Workbenches |
|---|
| Gear |
| Default shortcut |
|---|
| None |
| Introduced in version |
|---|
| 1.4.0 |
| See also |
|---|
| *None* |
|  |

## Description

The **FCGear PlanetaryGear** command calculates and creates a planetary gear assembly. A live preview helps to find valid settings.

Live preview in the 3D View → Finished planetary gear assembly (colors added for clarity)

## Usage

1. There are several ways to invoke the command:

  - Press the Planetary Gear Assembly button.
  - Select the **Gear →  Planetary Gear Assembly** option from the menu.

2. The **Planetary Gear Assembly** Task Panel opens.
3. Adjust the parameters and press OK To finish configuration and close the Task Panel
4. An assembly, a **PlanetaryGear** object, is created.
5. Optionally adjust further parameters in the Property View.

### Task Panel

This Task Panel is only available for adjustment before the planetary gear is created. Entries are stored in the properties of the **PlanetaryGear_Configuration** object and automatically distributed to the properties of the gear objects. After creation the parameters can still be adjusted in the Property View.

#### Gear data

- **Module**: Sets the Data**Module** property.
- **Pressure angle**: Sets the Data**pressure_angle** property.
- **Height**: Sets the Data**height** property.
- **Number of planets**: Sets the Data**num_planets** property.
- **Sun teeth**: Sets the Data**z_sun** property.
- **Planet teeth**: Sets the Data**z_planet** property.
- **Ring wall thickness**: Sets the Data**ring_thickness** property.

#### Profile shift

- **Sun**: Sets the Data**shift_sun** property.
- **Planet**: Sets the Data**shift_planet** property.
- **Ring**: Sets the Data**shift_ring** property.

#### Bores and backlash

- **Sun bore**: Sets the Data**hole_sun** property.
- **Planet bore**: Sets the Data**hole_planets** property.
- **Backlash**: Sets the Data**backlash** property.

#### Checkboxes

- **Assembly workbench with movable joints**: Sets the Data**use_assembly** property.
- **Live preview in the 3D view**: Toggles the live preview.

#### Calculation

This section consists of a dynamic list showing the calculated values of the properties in the **computed** group:

- **z_ring** = Data**z_ring** property.
- **Sun-planet distance** = Data**sun_planet_distance** property.
- **Planet-ring distance** = Data**sun_planet_distance** property. (no separate property, both distances depend on the planet gears' pitch circle radius)
- **Ring fixed** = Data**ratio_ring_fixed** property.
- **Sun fixed** and **Carrier fixed** seem to be calculated internally and do not relate to a property.
- The bottom line displays the content of the Data**validation_message** property, or "Configuration is valid" if the content is "OK".

## Properties

See also: Property View.

An FCGear **PlanetaryGear** object is derived from an Assembly::AssemblyObject object and inherits all its properties. It also has the following additional properties:

### Data

Part

- Data**_Part_ShapeCache** (`ShapeCache`):

 An FCGear **PlanetaryGear_Configuration** object is derived from an App::FeaturePython object and inherits all its properties. It also has the following additional properties:

### Data

accuracy

- Data**numpoints** (`Integer`): Number of points used per involute flank
- Data**simple** (`Bool`): Draw simplified cylinders instead of real teeth

assembly

- Data**assembly** (`Link`): Assembly container
- Data**carrier** (`Link`): Planet carrier
- Data**use_assembly** (`Bool`): Insert gears into an Assembly container and ground the ring gear

computed

- Data**ratio_ring_fixed** (`Float`): Ratio (carrier / sun) with ring fixed
- Data**sun_planet_distance** (`Length`): Sun-planet centre distance
- Data**validation_message** (`String`): Validation messages
- Data**z_ring** (`Integer`): Ring gear teeth

fillets

- Data**head_fillet** (`Float`): Fillet radius at the tooth tip, as a fraction of the module
- Data**root_fillet** (`Float`): Fillet radius at the tooth root, as a fraction of the module

gears

- Data**planet_gears** (`LinkList`): Planet gears
- Data**ring_gear** (`Link`): Ring gear
- Data**sun_gear** (`Link`): Sun gear

helical

- Data**double_helix** (`Bool`): Make every gear a herringbone gear
- Data**helix_angle** (`Angle`): Helix angle of every gear

hole

- Data**hole_planets** (`Length`): Bore diameter of the planet gears (0 for no bore)
- Data**hole_sun** (`Length`): Bore diameter of the sun gear (0 for no bore)

kinematics

- Data**carrier_angle** (`Angle`): Carrier rotation angle

parameters

- Data**height** (`Length`): Gear height
- Data**module** (`Length`): Module
- Data**num_planets** (`Integer`): Number of planet gears
- Data**pressure_angle** (`Angle`): Pressure angle
- Data**ring_thickness** (`Length`): Wall thickness of the ring gear rim
- Data**shift_planet** (`Float`): Planet profile shift
- Data**shift_ring** (`Float`): Ring profile shift
- Data**shift_sun** (`Float`): Sun profile shift
- Data**z_planet** (`Integer`): Planet gear teeth
- Data**z_sun** (`Integer`): Sun gear teeth

tolerance

- Data**backlash** (`Length`): Backlash of every mesh
- Data**clearance** (`Float`): Clearance between tooth tip and root
- Data**head** (`Float`): Addendum factor of sun and planet gears
- Data**head_ring** (`Float`): Addendum factor of the ring gear

version

- Data**version** (`String`): freecad.gears-version.

 For **RingGear** object properties see Internal Involute Gear, and for **SunGear** and **PlanetGear** object properties see Involute Gear.

## Notes

This tool does not work properly with the Assembly version in xwzCAD 2.1-pre yet. Objects seem to build correct but the positioning fails.

GearConnector Gear
