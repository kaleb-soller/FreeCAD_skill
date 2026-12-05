# Mesh RemoveComponents
<!-- source: https://wiki.freecad.org/Mesh_RemoveComponents | version: 26.3 | category: User_Documentation -->

AddFacet RemoveCompByHand Mesh

| Mesh_RemoveComponents |
| Menu location |
|---|
| Meshes → Remove Components |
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
| Mesh RemoveCompByHand, Arch SplitMesh |
|  |

## Description

The **Mesh RemoveComponents** command removes faces from mesh objects.

The Remove Components task panel

## Usage

1. The command uses the color red to mark selected faces. To see them properly:

  - The View**Display Mode** of the mesh objects ideally should be `Flat Lines`, but should at least show faces. If necessary use the Std DrawStyle command to override this property.
  - The View**Shape Color** of the mesh objects should not be red.

2. There are several ways to invoke the command:

  - Press the Remove Components button.
  - Select the **Meshes →  Remove Components** option from the menu.

3. The **Remove Components** task panel opens.
4. Use one or more of the **Select** options to select faces:

  - Press the Region button and while holding down the left mouse button draw a region, a closed spline, in the 3D View. Faces that match the **Region Options** and (partially) fall inside the region will be selected.
  - Press the All button to select all faces.
  - Press the Components button to select all components with fewer than the specified maximum number of faces. Here a component refers to a complete group of connected faces. Usually a mesh object contains a single component. But, for example after using the Mesh Merge command, a mesh object can contain multiple components.
  - Press the Pick Triangle button to select a single face in the 3D View. If the **Select whole component** option is checked, selecting a face will result in selecting the entire component the face belongs to.

5. Optionally use one or more of the **Deselect** options to deselect faces. These options are identical to the **Select** options, except that the number of faces for the Components button is a minimum number.
6. Optionally press the Invert button to invert the selection.
7. Press the Delete button to delete the selected faces.
8. Press the Close button to close the task panel and finish the command.

AddFacet RemoveCompByHand Mesh Mesh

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
