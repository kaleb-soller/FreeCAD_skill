# CfdOF MeshRegion
<!-- source: https://wiki.freecad.org/CfdOF_MeshRegion | version: 26.3 | category: User_Documentation -->

MeshFromShape PhysicsModel CfdOF

| CfdOF MeshRegion |
| Menu location |
|---|
| CfdOF → Mesh‏‎ refinement |
| Workbenches |
|---|
| CfdOF |
| Default shortcut |
|---|
| MR |
| Introduced in version |
|---|
| - |
| See also |
|---|
| CfdOF MeshFromShape |
|  |

## Description

The **CfdOF MeshRegion** command creates an object that holds data to add surface, volume and extrusion refinements to a background mesh. The data can be edited in a task panel.

## Usage

### Create refinement data object

1. Select a **[GeometryName]_Mesh** data object in the Tree View.
2. There are several ways to invoke the command:

  - Press the Mesh‏‎ refinement button.
  - Select the **CfdOF →  Mesh‏‎ refinement** option from the menu.

3. A **MeshRefinement** data object is added to the **[GeometryName]_Mesh** data object.
4. The task panel opens. See Options for more information.
5. Press the OK button to confirm and finish the command.
6. Optionally repeat the command to add more refinement data objects to the **[GeometryName]_Mesh** data object.

### Edit refinement data object

1. Double-click a **MeshRefinement** data object in the Tree View.
2. The task panel opens. See Options for more information.
3. Press the OK button to confirm and finish the command.

## Options

The task panel offers the following settings: CfdOF Mesh Refinement Surface task panel

### Surface Refinement
CfdOF Mesh Refinement Surface task panel Boundary Layers

### Volume Refinement
CfdOF Mesh Refinement Volume task panel

### Extrusion
CfdOF Mesh Refinement Extrusion task panel

CfdOF Mesh Refinement Extrusion task panel 2D Wedge

CfdOF Mesh Refinement Extrusion task panel Patch Normal

CfdOF Mesh Refinement Extrusion task panel Rotational

## Notes
MeshFromShape PhysicsModel CfdOF CfdOF

- **Menu:** Analysis container, CFD mesh, Mesh refinement, Interface dynamic refinement, Shockwave dynamic refinement, Select models, Add fluid properties, Fluid boundary, Initialise, Initialisation zone, Porous zone, Mean velocity force, Reporting function, Cfd scalar transport function, Solver job control

---

- **Additional:** Features, Install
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
