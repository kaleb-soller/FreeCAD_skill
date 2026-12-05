# Cables Compatibility with BIM Workbench
<!-- source: https://wiki.freecad.org/Cables_Compatibility_with_BIM_Workbench | version: 26.3 | category: User_Documentation -->

## Compatibility table of the Cables Workbench with the BIM Workbench

The table below contains a summary of areas in which the elements created in the Cables Workbench match the rules and structure from the BIM Workbench.

Elements are understood to be all objects with a shape type solid or compound of solids. There are currently six such objects in Cables Workbench: Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice

|  | Objects that meet the specified condition | Objects that don't meet the specified condition |
|---|---|---|
| Object is based on Arch Component class and inherit all its properties | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| Object contains valid IFC type and IFC Attributes upon creation | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object exports correctly to an .ifc file by using standard FreeCAD export tool | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object fits into the building hierarchy created in BIM Workbench in the Tree View (e.g. can be groupped under Arch BuildingPart) | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object supports Component → Move Base | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object supports Component → Move With Host | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object can make use of Component → Base property | Cable, CableConduit, (CableBox, CableConnector, ElectricalDevice) | CableLightPoint |
| The object supports Component → Additions/Subtractions | Cable, CableConduit, CableBox, CableConnector, CableLightPoint | ElectricalDevice |
| The object can make use of Material | Cable, CableConduit, CableBox, CableConnector, CableLightPoint, ElectricalDevice |  |
| The object can make use of MultiMaterial | Cable, CableBox, CableConnector, ElectricalDevice | CableConduit, CableLightPoint |

## Note 1

The object supports Component → Base property partially. It does not follow the base placement.
