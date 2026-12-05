# Mesh SplitComponents
<!-- source: https://wiki.freecad.org/Mesh_SplitComponents | version: 26.3 | category: User_Documentation -->

Merge CreateFlatMesh Mesh

| Mesh SplitComponents |
| Menu location |
|---|
| Meshes → Split by Components |
| Workbenches |
|---|
| Mesh |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Mesh Merge |
|  |

## Description

The **Mesh SplitComponents** command splits a mesh object into its components. A mesh component is a complete group of connected faces. For each component a new non-parametric mesh object, a Mesh Feature, is created. If the original mesh object contains only one component, and this is usually the case, a single new mesh object, effectively a copy, is created. This command is the counterpart of the Mesh Merge command.

## Usage

1. Select a single mesh object.
2. There are several ways to invoke the command:

  - Press the Split by Components button.
  - Select the **Meshes →  Split by Components** option from the menu.

## Properties

See: Mesh Feature.

Merge CreateFlatMesh Mesh Mesh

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
