# Cables CableLightPoint
<!-- source: https://wiki.freecad.org/Cables_CableLightPoint | version: 26.3 | category: User_Documentation -->

CableConnector ElectricalDevice Cables

| Cables CableLightPoint |
| Menu location |
|---|
| Cables → Cable Light Point |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| CL |
| Introduced in version |
|---|
| 0.1.0 |
| See also |
|---|
| Cables Cable, Cables CableBox, Cables SnapLines |
|  |

## Description

New concept of Cable Light Point Preset and SnapLines child object: introduced in version 0.3.0

The Cable Light Point creates a parametric light point object. The light point is a simple ring symbolizing the point where a cable exits from e.g. the wall to connect a light source (e.g. a lamp). It has default size upon creation, but some parameters, like **Diameter**, **Height** or **Thickness** can be changed later. The **Cable Light Point** belongs to the Arch Component class and inherits all of its properties. The **Cable Light Point** has SnapLines child object with two crosses. Each SnapLines cross can be used as attachment supports for cable passing through the ring. SnapLines object is not a part of Cable Light Point shape, it is a separate child object also visible in the Tree View.

**Cable Light Point** object can be colored by attaching desired Material to the **Material** property.

Example of the default Cable Light Point:
There are SnapLines crosses above and below the ring.

## Usage

1. Select the vertex, point on surface or object in the 3D View or select nothing.
2. Create Cable Light Point by one of these methods:

  - Press the Cable Light Point button.
  - Select the **Cables →  Cable Light Point** option from the menu.
  - Right-click in the Tree View or the 3D View and select the **Cables →  Cable Light Point** option from the context menu.

Once created the Cable Light Point is placed at the position of selected vertex, point or object in the 3D space (or at the point (0,0,0) if nothing was selected).

## Notes

- The SnapLines objects have reversed relation with their **Cable Light Point** parent to avoid cyclic dependencies. They are shown as a children in the Tree View only for visual organization of objects. Undesirable consequence: when the **Cable Light Point** is copied, all its child SnapLines objects must always be manually copied with it.
- SnapLines child object is created automatically, its shape and placement is controlled by **Cable Light Point**.

## Properties

A **Cable Light Point** object shares the common properties and behaviors of all Arch Components.

### Data

Cable Light Point

- Data**Claim Children** (`Bool`): If set to `true` it will claim the linked SnapLines as children in the Tree View (introduced in version 0.3.3).
- Data**Diameter** (`Length`): Specifies the outer diameter of the ring. The default diameter is 20 mm.
- Data**Height** (`Length`): Specifies the height of the ring. The default height is 5 mm.
- Data**Preset** (`Enumeration`): Specifies the predefined set of parameters for Cable Light Point. The default preset is `Customized`. This property is currently not used.
- Data**Preset In Library** (`Bool`): (read only) It indicates if selected **Preset** property exists in the local or built-in library. This property is currently not used.
- Data**Thickness** (`Length`): Specifies the wall thickness of the ring. The default thickness is 2 mm.
- Data**Use Snap Name In Labels** (`Bool`): For all dependent SnapLines objects, include their Snap Name property in their labels (introduced in version 0.4.0).

## Typical workflow

The way of building a **Cable Light Point** is very similar to the Cable Box Typical workflow or Cable Connector Typical workflow

Example of a cable ended inside Cable Light Point.

CableConnector ElectricalDevice Cables
