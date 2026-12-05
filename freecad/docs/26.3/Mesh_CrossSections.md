# Mesh CrossSections
<!-- source: https://wiki.freecad.org/Mesh_CrossSections | version: 26.3 | category: User_Documentation -->

SectionByPlane Merge Mesh

| Mesh CrossSections |
| Menu location |
|---|
| Meshes → Cutting → Cross-Sections |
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
| Mesh SectionByPlane |
|  |

## Description

The **Mesh CrossSections** command creates multiple cross sections across mesh objects. The cross sections are taken parallel to one of the main global planes (XY, XZ or YZ). For each set of cross sections a single Part Feature is created.

## Usage

1. Select one or more mesh objects.
2. There are several ways to invoke the command:

  - Press the Cross-Sections button.
  - Select the **Meshes → Cutting →  Cross-Sections** option from the menu.

3. The **Cross Sections** task panel opens.
4. The planes that will be used to create the cross sections are indicated in the 3D View, and will be updated based on the task panel inputs.
5. Select the **Guiding Plane**:

  - **XY**
  - **XZ**
  - **YZ**

6. Specify the **Position** of the guiding plane from the origin. The default position is based on the center of the bounding box of the selected mesh objects. Choosing a different guiding plane or toggling the **Sections** checkbox will reset the **Positon** to this default value.
7. Optionally check the **Sections** checkbox to create multiple cross sections:

  - **On both sides**: if checked, cross sections are created on both sides of the guiding plane.
  - **Count**: the number of cross sections.
  - **Distance**: the distance between the cross sections. The default value is based on the dimensions of the bounding box, the **On both sides** option, and the **Count** value. Changing the **Count** value will reset the **Distance** to this default value. Changing the **On both sides** option will recalculate the **Distance** (`*2.0` or `*0.5`). Note that the input box may be greyed out, but the value can in fact be changed.
  - Optionally check the **Connect edges if distance is less than** checkbox and specify a value.

8. Press the Apply button to create the set of cross sections.
9. Optionally change one or more settings and create additional sets of cross sections.
10. Press the OK button or the Cancel button to close the task panel and finish the command.

## Properties

See: Part Feature.

SectionByPlane Merge Mesh Mesh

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
