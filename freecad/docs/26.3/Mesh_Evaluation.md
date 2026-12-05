# Mesh Evaluation
<!-- source: https://wiki.freecad.org/Mesh_Evaluation | version: 26.3 | category: User_Documentation -->

RemeshGmsh EvaluateFacet Mesh

| Mesh Evaluation |
| Menu location |
|---|
| Meshes → Analyze → Evaluate and Repair |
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

The **Mesh Evaluation** command evaluates and repairs a mesh object.

The dialog box with the Folds on surface option enabled

## Usage

1. Optionally select a single mesh object.
2. There are several ways to invoke the command:

  - Press the Evaluate and Repair button.
  - Select the **Meshes → Analyze →  Evaluate and Repair** option from the menu.

3. A dockable dialog box opens.
4. Optionally press the Settings button to change the following settings:

  - **Check for non-manifold points**
  - **Enable check for folds on surface**
  - **Only consider zero area faces as degenerated**

5. If you have not yet selected a mesh object: select one from the dropdown list at the top of the dialog box.
6. The dialog contains 7 or 8 (if the **Folds on surface** option is enabled) test options.
7. Do not use the checkboxes, they will be checked automatically if errors are found.
8. Press any of the Analyze buttons to start a test.
9. Or use the Analyze button from the **All above tests together** option to run all 7 or 8 tests together.
10. Errors will be indicated in the dialog box, and also, with yellow and red markers, in the 3D View.
11. Optionally press one or more Repair buttons to repair the errors that were found.
12. Optionally press the Reset button to reset all test results. This will reset the dialog and remove the colored markers from the 3D View. If you want to repeat the same test or run all tests together there is no need to do this.
13. Optionally select a different mesh object from the dropdown list to continue testing and repairing.
14. Press the Close button to close the dialog box and finish the command.
15. The Refresh button does not work properly at this time.

## Notes

- This command does not detect holes. Mesh EvaluateSolid can be used for that.
- Repairing a mesh can mean that problematic elements are deleted from the mesh resulting in holes. Holes can be closed with the Mesh FillupHoles, Mesh FillInteractiveHole and Mesh AddFacet commands.
- See this forum post for an explanation of the mesh data structure. This information may help to understand why a mesh has problems.

RemeshGmsh EvaluateFacet Mesh Mesh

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
