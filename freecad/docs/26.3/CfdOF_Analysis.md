# CfdOF Analysis
<!-- source: https://wiki.freecad.org/CfdOF_Analysis | version: 26.3 | category: User_Documentation -->

MeshFromShape CfdOF

| CfdOF Analysis |
| Menu location |
|---|
| CfdOF → Analysis container‏‎ |
| Workbenches |
|---|
| CfdOF |
| Default shortcut |
|---|
| NC |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **CfdOF Analysis** command creates an Analysis container to hold all objects of a Computational Fluid Dynamic Analysis. This container is mandatory. A document can contain multiple Analysis containers.

## Usage

1. There are several ways to invoke the command:

  - Press the Analysis container‏‎ button.
  - Select the **CfdOF →  Analysis container‏‎** option from the menu.
  - Use the keyboard shortcut: N then C.

2. A CfdAnalysis container is created and set to active.
3. The following objects are automatically created inside the container:

  - PhysicsModel
  - FluidProperties
  - InitialiseFields
  - CfdSolver

4. Several commands can add objects to the container.

## Notes

- An Analysis container can be activated by double-clicking it in the Tree View.

MeshFromShape CfdOF CfdOF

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
