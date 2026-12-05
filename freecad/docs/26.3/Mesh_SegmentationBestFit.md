# Mesh SegmentationBestFit
<!-- source: https://wiki.freecad.org/Mesh_SegmentationBestFit | version: 26.3 | category: User_Documentation -->

Segmentation Smoothing Mesh

| Mesh SegmentationBestFit |
| Menu location |
|---|
| Meshes → Segmentation From Best-Fit Surfaces |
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
| Mesh Segmentation |
|  |

## Description

The **Mesh SegmentationBestFit** command creates separate mesh segments for specified surface types of a mesh object. The command can also identify their parameters which can be useful when re-engineering a mesh object.

## Usage

1. If you plan to identify the parameters of a surface type, note that the command uses the color red to mark the faces selected for this option. To see them properly:

  - The View**Display Mode** of the mesh object ideally should be `Flat Lines`, but should at least show faces. If necessary use the Std DrawStyle command to override this property.
  - The View**Shape Color** of the mesh object should not be red.

2. Select a single mesh object.
3. There are several ways to invoke the command:

  - Press the Segmentation From Best-Fit Surfaces button.
  - Select the **Meshes →  Segmentation From Best-Fit Surfaces** option from the menu.

4. The **Mesh Segmentation** task panel opens.
5. Optionally press one of the Parameters buttons to identify the parameters of a surface:

  - The **Surface Fit** dialog box opens.
  - Select one or more faces belonging to the surface:

    - Press the Region button and while holding down the left mouse button draw a region, a closed spline, in the 3D View. Faces that (partially) fall inside the region will be selected.
    - Press the Triangle button to select individual faces.
    - Optionally press the Clear button to clear the selection.

  - Press the Compute button to calculate the parameters.
  - Press the OK or Cancel button to close the dialog box.

6. Select the surface type(s) you wish to create mesh segments for:

  - **Plane**
  - **Cylinder**
  - **Sphere**

7. Specify the **Tolerance** values.
8. Specify the **Minimum number of faces** values.
9. Press the OK button.
10. The command will create a group containing separate mesh objects, each a segment of the original mesh object.
11. If the created group is empty try using the command again with modified settings.

Segmentation Smoothing Mesh Mesh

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
