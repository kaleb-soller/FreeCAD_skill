# Mesh Smoothing
<!-- source: https://wiki.freecad.org/Mesh_Smoothing | version: 26.3 | category: User_Documentation -->

SegmentationBestFit Decimating Mesh

| Mesh Smoothing |
| Menu location |
|---|
| Meshes → Smooth |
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
| *None* |
|  |

## Description

The **Mesh Smoothing** command smooths mesh objects by changing the position of their vertices.

The Smoothing task panel after choosing the Only selection option

## Usage

1. If you plan to smooth only certain areas, note that the command uses the color red to mark the faces selected for this option. To see them properly:

  - The View**Display Mode** of the mesh objects ideally should be `Flat Lines`, but should at least show faces. If necessary use the Std DrawStyle command to override this property.
  - The View**Shape Color** of the mesh objects should not be red.

2. Select one or more mesh objects.
3. There are several ways to invoke the command:

  - Press the Smooth button.
  - Select the **Meshes →  Smooth** option from the menu.

4. The **Smoothing** task panel opens.
5. If you only want to smooth selected areas: choose the **Only selection** option:

  - The **Selection** panel is added to the task panel.
  - Specify the region options:

    - **Respect only visible triangles**
    - **Respect only triangles with normals facing screen**

  - Press the Add button and while holding down the left mouse button draw a region, a closed spline, in the 3D View. Faces that match the region options and (partially) fall inside the region will be selected.
  - Optionally press the Clear button to clear the selection.

6. Select the smoothing **Method**:

  - **Taubin**
  - **Laplace**

7. Specify the **Parameters**:

  - **Iterations**: the higher this number the smoother the final result. The value also has an impact on the total processing time of the command. Avoid high values if the mesh objects have many points.
  - **λ**: the value must be in the `0` - `1` range.
  - **μ**: the value must be in the `0` - `1` range.

8. Press the OK button to finish the command.

SegmentationBestFit Decimating Mesh Mesh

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
