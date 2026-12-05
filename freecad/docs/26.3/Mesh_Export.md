# Mesh Export
<!-- source: https://wiki.freecad.org/Mesh_Export | version: 26.3 | category: User_Documentation -->

Import FromPartShape Mesh

| Mesh Export |
| Menu location |
|---|
| Meshes → Export Mesh… |
| Workbenches |
|---|
| Mesh |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Std Export, Import Export |
|  |

## Description

The **Mesh Export** command exports a mesh object to a mesh file format. Several file formats are supported.

## Usage

1. Select a single mesh object.
2. There are several ways to invoke the command:

  - Press the Export Mesh… button.
  - Select the **Meshes →  Export Mesh…** option from the menu.
  - Select the ** Export Mesh…** option from the Tree View context menu or 3D View context menu.

3. Select the correct file format in the dialog box.
4. Enter a filename. If you have selected the `All files (*.*)` option in the previous step, and do not specify a file extension here, the .stl extension will be used.
5. Press the Save button.

## Notes

- There are some export preferences related to Mesh Formats but these do not apply to this command. They are used by the Std Export command.

## Scripting

See also: FreeCAD Scripting Basics.

To export objects (including mesh objects) to a mesh file format use the `export` method of the Mesh module.

```
import FreeCAD
import Mesh

doc = FreeCAD.ActiveDocument

Mesh.export([doc.Cone, doc.Cylinder], "D:/testfiles/mymodel.stl")

```

Import FromPartShape Mesh Mesh

- **Miscellaneous:** Import Mesh, Export Mesh, Mesh From Shape, Regular solid, Unwrap Mesh, Unwrap Face
- **Modifying:** Harmonize Normals, Flip Normals, Fill Holes, Close Holes, Add Triangle, Remove Components, Remove Components Manually, Smooth, Refinement, Decimate, Scale

---

- **Boolean:** Union, Intersection, Difference
- **Cutting:** Cut, Trim, Trim With Plane, Section From Plane, Cross-Sections
- **Components and segmentation:** Merge, Split by Components, Segmentation, Segmentation From Best-Fit Surfaces

---

- **Analyze:** Evaluate and Repair, Face Info, Curvature Plot, Curvature Info, Evaluate Solid, Bounding Box Info
- **Additional:** Import Export Preferences, OpenSCAD Workbench, Mesh Scripting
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
