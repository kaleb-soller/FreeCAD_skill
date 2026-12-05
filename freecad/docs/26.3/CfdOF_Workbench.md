# CfdOF Workbench
<!-- source: https://wiki.freecad.org/CfdOF_Workbench | version: 26.3 | category: User_Documentation -->

CfdOF Workbench Icon

## Introduction

The CfdOF Workbench provides a Computational Fluid Dynamics (CFD) workflow for FreeCAD. This workbench aims to help users set up and run CFD analyses within the FreeCAD modeller, and serves as a front-end (GUI) for the popular OpenFOAM® CFD toolkit (www.openfoam.org, www.openfoam.com). It guides the user in selecting the relevant physics, specifying the material properties, generating a mesh, assigning boundary conditions and choosing the solver settings before running the simulation. Best practices are specified to maximise the stability of the solvers.

## Features

For a list of current features, please visit the CfdOF Features page.

## Installation

The CfdOF Workbench can be used on Linux, Windows, and macOS – although not widely tested. Since the workbench makes use of external solvers, the amount of manual setup will depend on the operating system that you are using.

See CfdOF Install for an overview. The upstream installation and setup instructions list the current prerequisites and platform-specific steps for configuring OpenFOAM and the other external tools used by the workbench.

## Workflow

The steps to carry out a Computational Fluid Dynamics are:

1. Pre-processing: setting up the analysis problem.

  1. Modelling the geometry: creating the geometry with FreeCAD, or importing it from a different application.
  2. Creating an analysis.

    1. Selecting suitable models for the interesting physical and chemical phenomena.
    2. Defining the fluid properties.
    3. Specifying the appropriate chemical and physical boundary conditions at cells which coincide with or touch the domain boundary
    4. Creating and checking the mesh for the geometrical model.

2. Solving: running an external OpenFOAM® solver from within FreeCAD.
3. Post-processing: exporting the results so they can be postprocessed with ParaView.
Workflow of the CfdOF Workbench

Workflow of the CfdOF Workbench

## Menu

- Analysis container: Creates a new container for Computational Fluid Dynamics.

- CFD mesh: Lets you build the background, or base, mesh from the geometry.

- Mesh refinement: Lets you refine the mesh on the surface and for a volume. Also lets you extrude a mesh.

- Dynamic mesh refinement:

:

- Interface dynamic refinement: Lets you...

:

- Shockwave dynamic refinement: Lets you...

- Select models: Lets you select the solver that is to be used in the CFD study.

- Add fluid properties: Lets you input the properties of the fluids to be used in the simulation.

- Fluid boundary: Lets you define the boundaries of the fluid domain.

- Initialise: Lets you...

- Initialisation zone: Lets you...

- Porous zone: Lets you...

- Mean velocity force: Lets you...

- Reporting function: Lets you...

- Cfd scalar transport function: Lets you...

- Solver job control: Lets you solve your analysis with OpenFOAM® and view the results in ParaView.

## Information

The following pages give further information on different topics of the CfdOF Workbench.

- Meshing: Tips regarding meshing.
- Viewing Mesh:
- Checking Mesh:
- Solver:
- Paraview:

## Tutorials

## Disclaimer

This offering is not approved or endorsed by OpenCFD Limited, producer and distributor of the OpenFOAM software via www.openfoam.com, and owner of the OPENFOAM® and OpenCFD® trademarks.

CfdOF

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
