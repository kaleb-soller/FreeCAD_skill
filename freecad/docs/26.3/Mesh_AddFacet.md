# Mesh AddFacet
<!-- source: https://wiki.freecad.org/Mesh_AddFacet | version: 26.3 | category: User_Documentation -->

FillInteractiveHole RemoveComponents Mesh

| Mesh AddFacet |
| Menu location |
|---|
| Meshes → Add Triangle |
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
| Mesh FillupHoles, Mesh FillInteractiveHole |
|  |

## Description

The **Mesh AddFacet** command adds faces along a boundary of an open mesh object. It can be used to fill holes.

## Usage

1. During the command edit mode will be active. In this mode it is impossible to rotate or pan the 3D View, although zooming still works. But you can temporarily switch out of edit mode with the Std ToggleNavigation command should you need to change the view.
2. Select a single open mesh object.
3. There are several ways to invoke the command:

  - Press the Add Triangle button.
  - Select the **Meshes →  Add Triangle** option from the menu.

4. If you hover over a vertex along a boundary of the mesh a yellow marker will appear and a left-click will select it.
5. Select two additional points to define a triangular face. The order of the three points, clockwise or counterclockwise, determines the direction of the normal of the face.
6. A menu pops up with the following options:

  - **Add Triangle**: adds the face to the mesh.
  - **Flip Normal**: flips the normal of the face. After selecting this option a left-click will again show the menu.
  - **Clear**: removes the selected points.

7. Optionally add more faces.
8. Choose **Finish** from the 3D View contex menu to finish the command.

## Notes

- For a clear indication of the orientation of the faces of mesh objects make sure the View**Lighting** property of the mesh objects is set to `One side`. The color of the back side of their faces will then depend on the backlight settings: **Edit → Preferences → Display → Light Sources → Backlight**. See: Preferences Editor.

FillInteractiveHole RemoveComponents Mesh Mesh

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
