# Cables Cable
<!-- source: https://wiki.freecad.org/Cables_Cable | version: 26.3 | category: User_Documentation -->

Profile CableConduit Cables

| Cables Cable |
| Menu location |
|---|
| Cables → Cable |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| CB |
| Introduced in version |
|---|
| 0.1.0 |
| See also |
|---|
| Cables Profile, Cables WireFlex, Cables Material |
|  |

## Description

The Cable creates a Cable object based on selected Cables WireFlex and Cables Profile. The CompoundPath can also be selected as a base wire (introduced in version 0.2.0). The **Cable** is fully parametric and is derived from Arch Pipe and inherits all of its properties. Some properties specific for **Arch Pipe** are hidden and not used by **Cable**.

The **Cable** automatically creates several subcomponents based on a given **Profile**. These are:

- Two profile Clones (**A_Profile** and **B_Profile**) positioned on both ends of a **Base** wire and aligned perpendicular to **Base** wire end edges.
- Several additional **WireFlex** subwires attacheched to A and B Profiles at central points of single conductor wires. **WireFlex** subwires are named according to **Sub Colors** property.

**Cable** object can be colored with Arch Multimaterial attached to the **Material** property. It is possible to create two-color cable insulation for the cable jacket or for any of the subwires (feature introduced in version 0.3.0). For details see Cable Materials.

Example of three-core flat cable:
Multimaterial cable shape and its base wire, profile and subwires.

## Usage

1. Select the existing WireFlex or CompoundPath in the 3D View.
2. Optionally select the existing Cable Profile in the 3D View or Tree View holding the CTRL key.
If the profile is not selected, a single-wire cable will be created.
3. Create cable by one of these methods:

  - Press the Cable button.
  - Select the **Cables →  Cable** option from the menu.
  - Right-click in the Tree View or the 3D View and select the **Cables →  Cable** option from the context menu.

Once created the cable is placed at the position of selected **WireFlex** in the 3D space.

## Notes

- All the cable subcomponents (base wire, subprofiles, subwires) are visible by default. They can be easily hidden by changing the **Show Sub Lines** property of a **Cable**.

- As a first step in Usage instead of selecting a single **WireFlex**, a series of many **WireFlex** and/or **CompoundPath** objects can be selected. Then a new **CompoundPath** is created from the selection and used as a base for a cable (introduced in version 0.2.0).

- First edge of each subwire has always the length = 5mm (hardcoded and cannot be changed by user) and is always perpendicular to attached subprofile. This is needed to ensure proper subwire shape creation.

- Any fillets are not applied by default. It can be adjusted by changing cable properties: **Base Wire Fillet Radius** and **Sub Wires Fillet Radius**. It is recommended to do this as a last step of a cable editing.

- The profile is mainly used to create cable with 2 wires and more. Although it is possible to create single-wire cable with double insulation using the profile, the simplest method to create a single-wire cable is to not use a profile at all.

- In rare cases it can happen that second profile (B_Profile) of a cable is in an error state after some changes of parameters. Then **Map Mode** of a B_Profile should be changed to `Deactivated` and recomputed. It will fix it.

## Properties

A **Cable** object shares the common properties and behaviors of all Arch Components.

A **Cable** is derived from Arch Pipe and inherits all of its properties. Some properties specific for **Arch Pipe** are hidden and not used by **Cable**.

### Data

Component

- Data**Base** (`Link`): The base wire of a cable.

For the other properties in the group see Arch Component.

Cable (structure introduced in version 0.2.0)

- Data**Auto Label Sub Lines** (`Bool`): If set to *true* the names of all subelements (base wire, subprofiles, subwires) will be renamed automatically. To refresh names the property should be changed to *false* and to *true* again. The ends of cable are named as *A* and *B*. Suffixes of subwire names are named after the names in **Sub Colors** property.
- Data**Cable Rotation** (`Angle`): Specifies the rotation angle of the subprofile *A*. The subprofile *B* rotation is calculated automatically. This parameter makes sense for flat cables.
- Data**Profile** (`Link`): The base profile of this cable. It determines number of wires in the cable. If not set, the single-wire cable is created.
- Data**Show Sub Lines** (`Bool`): If set to *true* all the subelements (base wire, profiles, sublines) are visible in the 3D View.
- Data**Sub Colors** (`StringList`): Used as colors recipe for **Material** property and source of names for **Auto Label Sub Lines** property. It contains the list of names with the following formula: *"Label:nr"*, where *Label* indicates the name of cable jacket, subwire insulation or conductor (examples: *J, L1, N, PE, CU*) and *nr* indicates subwire number (special numbers: *0* - cable jacket, *-1* - all others, used mainly for *CU* label). For cables created with 1-5 or 8 subwires the default values are put here. The property can be changed by clicking on … next to the property name. See also Cable Materials.
- Data**Sub Profiles** (`LinkList`): List of links to subprofiles A and B. They are created automatically as clones of main profile upon cable creation.
- Data**Sub Wires** (`LinkList`): List of links to all subwires on both ends of a cable (A and B). All subwires are created automatically upon cable creation.

Cable Shape (structure introduced in version 0.2.0)

- Data**Base Wire Fillet Radius** (`Length`): Specifies the radius of the fillets at the corners of the base wire.
- Data**Base Wire Path Type** (`Enumeration`): Specifies the Path Type of Base Wire. Default value = 'Wire'.
- Data**Conductor Gauge** (`Float`): Gauge of conductor wire if profile is not used (in mm²).
- Data**Insulation Thickness** (`Length`): Thickness of a single insulation if profile is not used.
- Data**Length** (`Length`): Shows the total length of a cable together with subwire ends.
- Data**Stripped Wire Length** (`Length`): The length of the bare conductor wire at the end of each subwire. Default value = 8mm.
- Data**Sub Wires Fillet Radius** (`Length`): Specifies the radius of the fillets at the corners of all subwires.
- Data**Sub Wires Path Type** (`Enumeration`): Specifies the Path Type of all Sub Wires. If value 'Customized' is selected, the different values of Sub Wires have been set independently. Default value = 'Wire'.
- Data**Sub Wires Shape Hidden** (`Bool`): It hides the shape of all subwires. It can be useful during editing of subwires (introduced in version 0.4.0).

Cable Shape Troubleshooting (structure introduced in version 0.4.0)

- Data**Auto Troubleshooting** (`Bool`): It enables automatic detection and resolution of shape-related issues
- Data**Aux Spine** (`Link`): Auxiliary spine. It can be used in case of troubles with the creation of the main shape. It may also be useful when creating twisted ribbon cables. It is created automatically if `AuxiliarySpine` is selected in the **Main Shape Build Mode** property. It can be edited like any other **Wire Flex** object. See also **Number Of Aux Points** property.
- Data**Bi Arcs Approx Tolerance** (`Length`): The tolerance for the BiArcs approximation of the main shape, if enabled. The smaller the value, the greater approximation accuracy, but also the higher number of arc segments.
- Data**Bi Normal Vector** (`Vector`): BiNormal vector for the `BiNormal` **Main Shape Build Mode**.
- Data**Frenet** (`Bool`): Enables Frenet mode when building main shape.
- Data**Main Shape Build Mode** (`Enumeration`): Selects the build mode of the main shape. The main shape means the shape of the main insulation jacket. Available options: `Standard`, `AuxiliarySpine`, `BiNormal`, `BiArcsApprox`.
- Data**Main Shape If Error** (`Enumeration`): It indicates the method for constructing the main shape in the event of an error. Available values: `BiArcs` (default) and `Partial`. The `Partial` can be useful for finding the point where an error occurs. In case of very complex and long cable shapes, adjusting the properties: **Surface Max Degree**, **Surface Max Segments** may be helpful.
- Data**Main Shape Status** (`String`): It shows the build status of the main shape of the cable.
- Data**Number Of Aux Points** (`Integer`): Number of points for the construction of a new auxiliary spine. In the `Auxiliary Spine` mode of the **Main Shape Build Mode** property, the auxiliary spine is created automatically based on the number of points indicated here. To change the number of points for a new auxiliary spine, enter a new value here and remove the old spine. A new auxiliary spine will be created automatically with the updated number of points.
- Data**Shape Mem Size** (`Integer`): (read only) It shows the amount of memory to store the cable shape (in KiB).
- Data**Surface Max Degree** (`Integer`): Maximum degree of the polynomial describing the curvature of the main shape surface. Increasing this value may help in the event of a shape creation error. A higher value means greater memory usage and slower rendering of the shape.
- Data**Surface Max Segments** (`Integer`): Maximum allowed number of segments that can be used to construct a surface along its guide path. Increasing this value may help in the event of a shape creation error. A higher value means greater memory usage and slower rendering of the shape.
- Data**Transition Mode** (`Enumeration`): Method of handling shape corners: `Transformed`, `RightCorners`, `RoundCorners` (default)

## Tutorials

- Quick cable creation

## Typical workflow

Creating a complete colored cable requires few steps:

1. Create cable as described in Usage
2. Rename the cable as desired. If the property **Auto Label Sub Lines** is set, then all cable subcomponents will be renamed accordingly. The suffixes of subwires names follow the color labels in the **Sub Colors** property. These labels can also be changed as desired.
3. Create default multimaterial set as described in Cable Materials. Adjust created materials or leave the defaults.
4. Assign selected multimaterial to the **Material** property of a cable.
5. Make sure the color labels in the **Sub Colors** property correspond to the names in the chosen multimaterial. This ensures proper colors of the cable and all of its subwires.
6. Single subwire can be edited as any WireFlex and can be attached to other elements, e.g. to Cable Connector. Note: first edge of each subwire has always the length = 5mm (hardcoded and can't be changed by user) and is always perpendicular to attached subprofile. This is needed to ensure proper subwire shape creation.

Profile CableConduit Cables
