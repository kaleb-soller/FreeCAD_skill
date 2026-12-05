# Mesh Decimating
<!-- source: https://wiki.freecad.org/Mesh_Decimating | version: 26.3 | category: User_Documentation -->

Smoothing Scale Mesh

| Mesh Decimating |
| Menu location |
|---|
| Meshes → Decimate |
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
| *None* |
|  |

## Description

The **Mesh Decimating** command reduces the number of faces in mesh objects.

## Usage

1. Select one or more mesh objects.
2. There are several ways to invoke the command:

  - Press the Decimate button.
  - Select the **Meshes →  Decimate** option from the menu.

3. The **Decimating** task panel opens.
4. Specify the **Reduction**:

  - If only one mesh object has been selected and you choose the **Absolute number** option:

    - Move the slider or enter a number to specify an absolute number of faces.

  - In other cases:

    - Move the slider or enter a number to specify a percentage of faces.
    - Specify the **Tolerance**. The tolerance parameter in the mesh simplification process acts like a quality control setting. Imagine you're trying to simplify a detailed sculpture into a rougher shape without losing too much of its important features. By setting a higher tolerance, you allow for bigger changes and more simplification, resulting in a rougher shape. A lower tolerance means the simplification process will be more careful and only make small adjustments, keeping the shape closer to the original. If the tolerance is set to zero, the process will simplify the shape as much as possible within its rules, aiming for a balance between reducing complexity and keeping the original form recognizable.

5. Press the OK button to finish the command.

Smoothing Scale Mesh Mesh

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
