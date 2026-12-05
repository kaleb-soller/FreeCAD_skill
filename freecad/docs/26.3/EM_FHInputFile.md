# EM FHInputFile
<!-- source: https://wiki.freecad.org/EM_FHInputFile | version: 26.3 | category: User_Documentation -->

FHSolver EM

| EM FHInputFile |
| Menu location |
|---|
| EM → FHInputFile |
| Workbenches |
|---|
| EM |
| Default shortcut |
|---|
| EI |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| EM FHSolver |
|  |

## Description

The FHInputFile tool creates the input FastHenry file based on the Document EM workbench objects.

## Usage

To create a FastHenry input file:

1. Create one EM FHSolver object and other EM workbench objects representing the 3D geometry as required for your model.
2. Press the EM FHInputFile button, or press E then I keys.

### Remarks

- In case a file with the same name in the given folder as specified in the EM FHSolver object already exists, you will be prompted to overwrite or not.

- The Document can also contain non-EM Workbench objects. They will be ignored when creating the FastHenry input file. So you can use any other kind of FreeCAD object as guide for your EM Workbench models.

## Scripting

See also: FreeCAD Scripting Basics.

The FHInputFile command can be used in macros and from the Python console by using the following function:

```
node = createFHInputFile(doc=None,filename=None,folder=None)

```

- Outputs a FastHenry input file based on the active document geometry.
- `doc` is the Document object that must contain at least one EM_FHSolver object and the relevant geometry. If no `doc` is given, the active document is used, if any.
- `filename` is the filename to use. If not passed as an argument, the Data**Filename** property of the FHSolver object contained in the document will be used. If the Data**Folder** string in the FHSolver object is empty, the function builds a filename concatenating the document name with the default extension `EMFHSOLVER_DEF_FILENAME`.
- `folder` is the folder where the file will be stored. If not passed as an argument, the Data**Folder** property of the FHSolver object contained in the document will be used. If the Data**Folder** string in the FHSolver object is empty, the function defaults to the user's home path (e.g. in Windows "C:\Users\username\Documents", in Linux "/home/username")

Example:

```
import FreeCAD, EM

fhsolver = EM.createFHInputFile()

```

FHSolver EM Electromagnetics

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
