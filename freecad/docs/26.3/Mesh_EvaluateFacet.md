# Mesh EvaluateFacet
<!-- source: https://wiki.freecad.org/Mesh_EvaluateFacet | version: 26.3 | category: User_Documentation -->

Evaluation CurvatureInfo Mesh

| Mesh EvaluateFacet |
| Menu location |
|---|
| Meshes → Analyze → Face Info |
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

The **Mesh EvaluateFacet** command shows information about faces of mesh objects.

```
Mesh: Ellipsoid Facet 3631: Points: <1817, 1818, 1866>, Neighbours: <3534, 3632, 3630>
Triangle: <[1.964574, 0.047063, 0.748046], [1.937166, 0.062461, 0.992797], [1.964574, -0.047063, 0.748046]>

```

Example of the information displayed in the Report View

## Usage

1. It is advisable to enable the Report View. The command will display detailed information there.
2. There are several ways to invoke the command:

  - Press the Face Info button.
  - Select the **Meshes → Analyze →  Face Info** option from the menu.

3. The cursor changes to a pipette icon.
4. Select a face of a mesh object.
5. Its index is displayed in the 3D View.
6. Additional information is shown in the Report View:

  - The internal name of the mesh object.
  - The index of the selected face.
  - The indices of the three face points.
  - The indices of the faces that share an edge with the selected face.
  - The coordinates of the face points.

7. Optionally select more faces.
8. Select the **Leave Info Mode** option from the 3D View context menu to finish the command.

Evaluation CurvatureInfo Mesh Mesh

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
