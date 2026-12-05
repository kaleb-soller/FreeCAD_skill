# Mesh RemeshGmsh
<!-- source: https://wiki.freecad.org/Mesh_RemeshGmsh | version: 26.3 | category: User_Documentation -->

FromPartShape Evaluation Mesh

| Mesh RemeshGmsh |
| Menu location |
|---|
| Meshes → Refinement |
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
| Mesh FromPartShape |
|  |

## Description

The **Mesh RemeshGmsh** command remeshes a mesh object using the Gmsh mesher. The new mesh can be finer or coarser.

## Usage

1. Select a single mesh object.
2. There are several ways to invoke the command:

  - Press the Refinement button.
  - Select the **Meshes →  Refinement** option from the menu.

3. The **Remesh by Gmsh** task panel opens.
4. Specify the required settings. See the Gmsh mesher settings of the Mesh FromPartShape command.
5. Press the Apply button to remesh the mesh object.
6. Optionally change one or more settings and again press the Apply button until the new mesh is to your liking.
7. Press the Close button to close the task panel and finish the command.

## Notes

- In some cases this command will produce a mesh with flipped normals. The Mesh FlipNormals command can be used to correct this.

## Properties

See: Mesh Feature.

FromPartShape Evaluation Mesh Mesh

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
