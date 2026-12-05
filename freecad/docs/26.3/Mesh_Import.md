# Mesh Import
<!-- source: https://wiki.freecad.org/Mesh_Import | version: 26.3 | category: User_Documentation -->

Export Mesh

| Mesh Import |
| Menu location |
|---|
| Meshes → Import Mesh… |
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
| Std Import, Std Open, Import Export |
|  |

## Description

The **Mesh Import** command imports geometry from a mesh file format into the active document. Several file formats are supported. The command creates a non-parametric mesh object, a Mesh Feature.

## Usage

1. There are several ways to invoke the command:

  - Press the Import Mesh… button.
  - Select the **Meshes →  Import Mesh…** option from the menu.
  - Select the ** Import Mesh…** option from the Tree View context menu or 3D View context menu. This option is only available if an existing mesh object has been selected. Note that the selected object is actually not used or modified by the command.

2. Optionally select the correct file format in the dialog box.
3. Select a file.
4. Press the Open button.

## Supported file formats

The command supports: stl, ast, bms, obj, off, iv, ply, nas and bdf files. For the NASTRAN (nas/bdf) file format, only GRID, CTRIA3 and CQUAD4 cards are supported.

## Properties

See: Mesh Feature.

## Scripting

See also: FreeCAD Scripting Basics.

To import a mesh file use the `insert` method of the Mesh module.

```
import Mesh
Mesh.insert("D:/testfiles/cylinder.stl")

```

Export Mesh Mesh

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
