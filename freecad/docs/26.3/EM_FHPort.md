# EM FHPort
<!-- source: https://wiki.freecad.org/EM_FHPort | version: 26.3 | category: User_Documentation -->

FHEquiv FHSolver EM

| EM FHPort |
| Menu location |
|---|
| EM → FHPort |
| Workbenches |
|---|
| EM |
| Default shortcut |
|---|
| EP |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| EM FHNode, EM FHSegment, EM FHPath, EM FHPlane, EM FHEquiv |
|  |

## Description

The FHPort tool creates a FastHenry port between two FHNode objects.

FastHenry FHPort

## Usage

The FHPort object is based on the two existing FHNodes between which it will create a FastHenry port.

1. Select two FHNode objects
2. Press the EM FHPort button, or press E then P keys.

### Remarks

- The first node you select is the positive node of the port, and the arrow that is the shape of the FHPort object will point in this direction.

## Properties

- Data**NodePos**: the positive FHNode of the FastHenry port
- Data**NodeNeg**: the negative FHNode of the FastHenry port

## Scripting

See also: FreeCAD Scripting Basics.

The FHPort object can be used in macros and from the Python console by using the following function:

```
port = makeFHPort(nodePos=None,nodeNeg=None,name='FHPort')

```

- Creates a `FHPort` object.
- `nodePos` is the positive node FHNode object of the FastHenry port.
- `nodeNeg` is the negative node FHNode object of the FastHenry port.
- `name` is the name of the object

Example:

```
import FreeCAD, EM

fhnode_p = EM.makeFHNode(X=1.0,Y=0,Z=0)
fhnode_n = EM.makeFHNode(X=0,Y=1.0,Z=0)

fhport = EM.makeFHPort(fhnode_p, fhnode_n)

```

FHEquiv FHSolver EM Electromagnetics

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
