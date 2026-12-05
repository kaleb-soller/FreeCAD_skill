# CfdOF Features
<!-- source: https://wiki.freecad.org/CfdOF_Features | version: 26.3 | category: User_Documentation -->

SolverControl Install CfdOF

## Current Features

The CfdOF Workbench currently has the following features.

### Flow physics

- Incompressible, laminar flow (simpleFoam, pimpleFoam)
- Support for various RANS, LES and DES turbulent flow models
- Incompressible free-surface flow (interFoam, multiphaseInterFoam)
- Compressible buoyant flow (buoyantSimpleFoam, buoyantPimpleFoam)
- High-speed compressible flow (HiSA)
- Porous regions and porous baffles
- Basic material database
- Flow initialisation with a potential solver
- Solution of arbitrary passive scalar transport functions

### Meshing

- Cut-cell Cartesian meshing with boundary layers (cfMesh)
- Cut-cell Cartesian meshing with baffles (snappyHexMesh)
- Tetrahedral meshing using Gmsh, including conversion to polyhedral dual mesh
- Post-meshing check mesh
- Support for dynamic mesh adaptation for supported solvers

### Post-processing and monitoring

- Postprocessing using Paraview
- Basic support for force-based function objects (Forces, Force Coefficients)
- Basic support for probes

### Other features

- Runs on Windows 7-11 and Linux
- Unit/regression testing
- Case builder using an extensible template structure
- Macro scripting
- Support for distributed parallel (cluster) runs via mpiexec & --hostfile

SolverControl Install CfdOF CfdOF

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
