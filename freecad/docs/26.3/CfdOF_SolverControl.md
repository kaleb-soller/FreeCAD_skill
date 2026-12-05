# CfdOF SolverControl
<!-- source: https://wiki.freecad.org/CfdOF_SolverControl | version: 26.3 | category: User_Documentation -->

FluidMaterial Features CfdOF

| CfdOF SolverControl |
| Menu location |
|---|
| CfdOF → Solver job control |
| Workbenches |
|---|
| CfdOF |
| Default shortcut |
|---|
| SC |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **CfdOF SolverControl** command opens a task panel to solve the analysis using OpenFOAM and open the results in Paraview.

## Usage

### Solve and View Results

1. Press the Write Case button.
2. Press the Run button.

  - A plot will open in a new tab to plot residuals. In a steady-state analysis, the solver will continue until all residuals are below a specified value (0.001 by default), or for a specified number of iterations (2000 by default). In a transient analysis, it continues until a specified end time is reached (1.0 s). These defaults can be changed in the Data Tab of the Property View. The plotted residuals should decrease over time. If they increase (diverge), the results will be inaccurate, but that can sometimes be fixed by improving the mesh quality or changing boundary conditions.

3. Press the ParaView button.

  - This opens Paraview in a new window for viewing results. ParaView supports color maps, vector fields, and charts. See ParaView Documentation for help.

## Options

When **Solve in Parallel** is checked, OpenFOAM will run with multiple CPU cores.

## Notes

- OpenFOAM and ParaView must be installed in the locations specified in the CfdOF Preferences Panel. See CfdOF Install.

FluidMaterial Features CfdOF CfdOF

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
