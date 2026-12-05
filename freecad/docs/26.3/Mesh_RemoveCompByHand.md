# Mesh RemoveCompByHand
<!-- source: https://wiki.freecad.org/Mesh_RemoveCompByHand | version: 26.3 | category: User_Documentation -->

RemoveComponents Segmentation Mesh

| Mesh RemoveCompByHand |
| Menu location |
|---|
| Meshes → Remove Components Manually |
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
| Mesh RemoveComponents, Arch SplitMesh |
|  |

## Description

The **Mesh RemoveCompByHand** command removes components from mesh objects.

## Usage

1. A component refers to a complete group of connected faces. Usually a mesh object contains a single component. But, for example after using the Mesh Merge command, a mesh object can contain multiple components.
2. The command uses the color red to mark selected components. To see them properly:

  - The View**Display Mode** of the mesh objects ideally should be `Flat Lines`, but should at least show faces. If necessary use the Std DrawStyle command to override this property.
  - The View**Shape Color** of the mesh objects should not be red.

3. Select the **Meshes →  Remove Components Manually** option from the menu.
4. The cursor changes to a hand icon.
5. Select the components you wish to delete in the 3D View.
6. Optionally select **Clear Selected Faces** from the 3D View context menu to deselect all components.
7. Select **Delete Selected Faces** from the 3D View context menu to delete the selected components.
8. Select **Leave Removal Mode** from the 3D View context menu to finish the command.

RemoveComponents Segmentation Mesh Mesh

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
