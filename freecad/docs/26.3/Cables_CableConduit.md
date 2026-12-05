# Cables CableConduit
<!-- source: https://wiki.freecad.org/Cables_CableConduit | version: 26.3 | category: User_Documentation -->

Cable CableBox Cables

| Cables CableConduit |
| Menu location |
|---|
| Cables → CableConduit |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| CD |
| Introduced in version |
|---|
| 0.2.0 |
| See also |
|---|
| Cables WireFlex |
|  |

## Description

The Cables CableConduit tool creates a CableConduit object based on selected Cables WireFlex or Cables CompoundPath and optionally a profile. The **CableConduit** is fully parametric and is derived from Arch Pipe and inherits all of its properties.

This element is designed to model additional layers used to build cable conduits, harnesses or cable assemblies. It can group other conduits or cables as its children under Tree View and take a shape which is a compound of its own parametric shape and shapes of its children.

Two sets of CableConduits (MC1, MC2):
MC1 conduit includes two other conduits C1, C2 and cable CB1.
MC2 conduit includes conduit C3 and cable CB2.

## Usage

1. Select at least one existing wire object (see Note 1) in the 3D View or Tree View.
2. Create **CableConduit** by one of these methods:

  - Press the CableConduit button.
  - Select the **Cables →  CableConduit** option from the menu.
  - Right-click in the Tree View or the 3D View and select the **Cables →  CableConduit** option from the context menu.

## Example

The example shows connection of several **CableConduit**s and **Cable**s. For details see the example document file: Harness Example.FCStd.

Example usage of CableConduit

## Notes

- Note 1: The following wire objects can be safely used for selection as base for CableConduit: WireFlex, CompoundPath, Draft Wire . Other objects containing **Points** property (e.g. Draft BSpline, Draft BezCurve) can also be used, but results can be different from the expected outcome. See CompoundPath Notes.
- Note 2: If more than one object was selected when creating a **CableConduit**, a new CompoundPath object is created first and then the **CableConduit** is created based on it.
- Note 3: Optional profile can be added later after **CableConduit** creation. The following paremetric profile types are possible without external profile: Circle, Square, Rectangle. For details see Arch Pipe Properties.

## Properties

### Data

Component

- Data**Base** (`Link`): The base wire of a cable.

For the other properties in the group see Arch Component.

Conduit

- Data**Auto Label Base** (`Bool`): If set to `true` the name of a base wire will be renamed automatically. To refresh name the property should be changed to `false` and to `true` again.
- Data**Merge Sub Conduits** (`Bool`): If set to `true` all objects from **Sub Conduits** property will be merged into final shape. The Part Compound object containing Sub Conduits is created first, then it is added to final shape together with **CableConduit** own shape.
- Data**Show Sub Conduits** (`Bool`): Shows/hides all subconduits. This works only if **Merge Sub Conduits** is set to `true`.
- Data**Sub Conduits** (`Link List`): List of conduits or cables belonging to the bundle.

Conduit Dimensions

- Data**Gauge** (`Float`): Outer gauge of the conduit. Unit: [mm^2]. It is correlated with dimension properties: **Diameter**, **Width** and **Height** depending on **Profile Type** property.
- Data**Insulation Thickness** (`Length`): Thickness of insulation if profile not used. It keeps the same value as **Wall thickness**.

Conduit Shape Troubleshooting (structure introduced in version 0.4.0)

- Data**Auto Troubleshooting** (`Bool`): It enables automatic detection and resolution of shape-related issues
- Data**Aux Spine** (`Link`): Auxiliary spine. It can be used in case of troubles with the creation of the main shape. It may also be useful when creating twisted ribbon cables. It is created automatically if `AuxiliarySpine` is selected in the **Main Shape Build Mode** property. It can be edited like any other **Wire Flex** object. See also **Number Of Aux Points** property.
- Data**Bi Arcs Approx Tolerance** (`Length`): The tolerance for the BiArcs approximation of the main shape, if enabled. The smaller the value, the greater approximation accuracy, but also the higher number of arc segments.
- Data**Bi Normal Vector** (`Vector`): BiNormal vector for the `BiNormal` **Main Shape Build Mode**.
- Data**Frenet** (`Bool`): Enables Frenet mode when building main shape.
- Data**Main Shape Build Mode** (`Enumeration`): Selects the build mode of the main shape. The main shape means the shape of the main insulation jacket. Available options: `Standard`, `AuxiliarySpine`, `BiNormal`, `BiArcsApprox`.
- Data**Main Shape If Error** (`Enumeration`): It indicates the method for constructing the main shape in the event of an error. Available values: `BiArcs` (default) and `Partial`. The `Partial` can be useful for finding the point where an error occurs. In case of very complex and long conduit shapes, adjusting the properties: **Surface Max Degree**, **Surface Max Segments** may be helpful.
- Data**Main Shape Status** (`String`): It shows the build status of the main shape of the conduit.
- Data**Number Of Aux Points** (`Integer`): Number of points for the construction of a new auxiliary spine. In the `Auxiliary Spine` mode of the **Main Shape Build Mode** property, the auxiliary spine is created automatically based on the number of points indicated here. To change the number of points for a new auxiliary spine, enter a new value here and remove the old spine. A new auxiliary spine will be created automatically with the updated number of points.
- Data**Shape Mem Size** (`Integer`): (read only) It shows the amount of memory to store the conduit shape (in KiB).
- Data**Surface Max Degree** (`Integer`): Maximum degree of the polynomial describing the curvature of the main shape surface. Increasing this value may help in the event of a shape creation error. A higher value means greater memory usage and slower rendering of the shape.
- Data**Surface Max Segments** (`Integer`): Maximum allowed number of segments that can be used to construct a surface along its guide path. Increasing this value may help in the event of a shape creation error. A higher value means greater memory usage and slower rendering of the shape.
- Data**Transition Mode** (`Enumeration`): Method of handling shape corners: `Transformed`, `RightCorners`, `RoundCorners` (default)

Pipe

See Arch Pipe Properties.

Cable CableBox Cables
