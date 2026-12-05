# EM FHEquiv
<!-- source: https://wiki.freecad.org/EM_FHEquiv | version: 26.3 | category: User_Documentation -->

FHPlaneAddRemoveNodeHole FHPort EM

| EM FHEquiv |
| Menu location |
|---|
| EM → FHEquiv |
| Workbenches |
|---|
| EM |
| Default shortcut |
|---|
| EE |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| EM FHNode, EM FHSegment, EM FHPath, EM FHPlane, EM FHPort |
|  |

## Description

The FHEquiv tool short-circuits two FHNode objects.

FastHenry FHEquiv

## Usage

The FHEquiv object is based on the two existing FHNodes that it will short-circuit.

1. Select two FHNode objects
2. Press the EM FHEquiv button, or press E then E keys.

### Remarks

- If you need to short-circuit multiple nodes, just create multiple FHEquiv nodes. You don't need a full mesh of FHEquiv nodes, as of course if node1 is shorted with node2, and node2 is shorted with node3, also node1 will result shorted with node3.

## Properties

- Data**Node1**: the first FHNode to short-circuit
- Data**Node2**: the second FHNode to short-circuit

## Scripting

See also: FreeCAD Scripting Basics.

The FHEquiv object can be used in macros and from the Python console by using the following function:

```
equiv = makeFHEquiv(node1=None,node2=None,name='FHEquiv')

```

- Creates a `FHEquiv` object.
- `node1` is the first node FHNode object to short-circuit.
- `node2` is the second node FHNode object to short-circuit.
- `name` is the name of the object

Example:

```
import FreeCAD, EM

fhnode1 = EM.makeFHNode(X=1.0,Y=0,Z=0)
fhnode2 = EM.makeFHNode(X=0,Y=1.0,Z=0)

fhequiv = EM.makeFHEquiv(fhnode1, fhnode2)

```

FHPlaneAddRemoveNodeHole FHPort EM Electromagnetics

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
