# EM FHPlaneAddRemoveNodeHole
<!-- source: https://wiki.freecad.org/EM_FHPlaneAddRemoveNodeHole | version: 26.3 | category: User_Documentation -->

FHPlaneHole FHEquiv EM

| EM FHPlaneAddRemoveNodeHole |
| Menu location |
|---|
| EM → FHPlaneAddRemoveNodeHole |
| Workbenches |
|---|
| EM |
| Default shortcut |
|---|
| EA |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| EM FHPlane, EM FHNode, EM FHPlaneHole |
|  |

## Description

The FHPlaneAddRemoveNodeHole tool inserts or removes FHNodes or FHPlaneHoles from a FHPlane object.

Nodes added (blue) and removed (red) from a FHPlane, and a FHPlaneHole removed from the FHPlane (not cutting a hole in the plane)

## Usage

To remove one or multiple FHNode objects or FHPlaneHole objects from a FHPlane:

1. Select all the EM FHNode objects or EM FHPlaneHole objects that you want to remove from the FHPlane (note that you need to expand the list of children of the FHPlane if you want to select these object from the Tree View instead of from the current 3D View).
2. Press the EM FHPlaneAddRemoveNodeHole button, or press E then A keys.

To insert one or multiple FHNode objects or FHPlaneHole objects into a FHPlane:

1. Select the EM FHPlane and all the EM FHNode objects or EM FHPlaneHole objects that you want to insert in the FHPlane.
2. Press the EM FHPlaneAddRemoveNodeHole button, or press E then A keys.

### Remarks

You can also remove FHNode objects or FHPlaneHole objects from a FHPlane, and insert one or multiple FHNode objects or FHPlaneHole objects into a FHPlane at the same time. All FHNode objects or FHPlaneHole objects that already belong to a FHPlane will be removed from that FHPlane, while the others will be added to the selected FHPlane.

## Scripting

See also: FreeCAD Scripting Basics.

To add or remove FHNode or FHPlaneHole objects from a FHPlane via Python scripting, just add or remove the objects from the relevant properties of the FHPlane object. The PropertyList is monitored for changes, so the FHNode or FHPlaneHole will be handled as expected (change of color, etc.)

FHPlaneHole FHEquiv EM Electromagnetics

- **FastHenry tools**: FHNode, FHSegment, FHPath, FHPlane, FHPlaneHole, FHPlaneAddRemoveNodeHole, FHEquiv, FHPort, FHSolver, FHInputFile
- **FasterCap tools**: see GitHub source code
User documentation

- **Getting started**
- **Installation:** Download, Windows, Linux, Mac, Additional components, Docker, AppImage, Ubuntu Snap
- **Basics:** About FreeCAD, Interface, Mouse navigation, Selection methods, Object name, Preferences, Workbenches, Document structure, Properties, Help FreeCAD, Donate

---

- **Help:** Tutorials, Video tutorials
- **Workbenches:** Std Base, Assembly, BIM, CAM, Draft, FEM, Inspection, Material, Mesh, OpenSCAD, Part, PartDesign, Points, Reverse Engineering, Robot, Sketcher, Spreadsheet, Surface, TechDraw, Test Framework

---

- **Addons:** Addon Manager, External workbenches, Scripting and macros

---

- **Hubs:** User hub, Power users hub, Developer hub
