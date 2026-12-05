# Mesh Segmentation
<!-- source: https://wiki.freecad.org/Mesh_Segmentation | version: 26.3 | category: User_Documentation -->

RemoveCompByHand SegmentationBestFit Mesh

| Mesh Segmentation |
| Menu location |
|---|
| Meshes → Segmentation |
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
| Mesh SegmentationBestFit |
|  |

## Description

The **Mesh Segmentation** command creates separate mesh segments for specified surface types of a mesh object.

## Usage

1. Select a single mesh object.
2. There are several ways to invoke the command:

  - Press the Segmentation button.
  - Select the **Meshes →  Segmentation** option from the menu.

3. The **Mesh Segmentation** task panel opens.
4. Optionally check the **Smooth mesh** option and specify a value for the smoothness of the mesh. The higher the value the smoother the mesh is assumed to be. Specifying `0` has the same effect as unchecking this option. Do not select this option if you want to create planar segments.
5. Select the surface type you wish to create mesh segments for. You can select more than one type, but this can lead to poorer results. The available surface types are:

  - **Plane**
  - **Cylinder**
  - **Sphere**
  - **Freeform**

6. Specify the required settings. Make sure the **Tolerance** values are not too low, and the **Minimum number of faces** values not too high.
7. Press the OK button.
8. The command will create a group containing separate mesh objects, each a segment of the original mesh object.
9. If the created group is empty try using the command again with modified settings.

## Notes

- The current version of the command has trouble identifying faces at the edges of surface types.
- In some cases the Mesh SegmentationBestFit command will produce better results.

RemoveCompByHand SegmentationBestFit Mesh Mesh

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
