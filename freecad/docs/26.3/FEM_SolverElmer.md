# FEM SolverElmer
<!-- source: https://wiki.freecad.org/FEM_SolverElmer | version: 26.3 | category: User_Documentation -->

Solver CalculiX Solver Mystran FEM

| FEM SolverElmer |
| Menu location |
|---|
| Solver → Solvers → Solver Elmer |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| SE |
| Introduced in version |
|---|
| - |
| See also |
|---|
| FEM SolverElmer SolverSettings, FEM Solver CalculixCxxtools, FEM Solver Z88, FEM tutorial |
|  |

## Description

Elmer is an open source multiphysical simulation software mainly developed by CSC - IT Center for Science (CSC). Elmer development was started 1995 in collaboration with Finnish Universities, research institutes and industry. After it's open source publication in 2005, the use and development of Elmer has become international.

Elmer includes physical models of fluid dynamics, structural mechanics, electromagnetics, heat transfer and acoustics, for example. These are described by partial differential equations which Elmer solves by the Finite Element Method (FEM).

Creating the SolverElmer object in the Analysis container in FreeCAD, gives access to the Elmer Equations for simple or multiphysical analysis.

Since FreeCAD already has an extensive integration of Calculix and Z88 as solvers for mechanical and thermo-mechanical analysis, Elmer will be preferred for computational fluid dynamics (CFD), heat, electrostatics and electrodynamics. It can also be used for mechanical FEA through the Elasticity equation or any combination of the aforementioned equations. This combination makes Elmer the preferred choice for multi-physics analyses.

## Installation

Elmer requires two components to be interfaced with FreeCAD:

- ElmerSolver is handling the computation
- ElmerGrid is the interface handling meshes

There are standalone programs for both of these applications but their installation and usage are beyond the scope of the FreeCAD integration.

1. Download and install the version best suited to your Operating System (Windows or Linux). It is recommended to install the `mpi` version to get multi-core support.
2. In FreeCAD switch to the FEM Workbench and go to **Edit → Preferences → FEM → Elmer**
3. In the FEM preferences set the correct path for both `ElmerSolver` and `ElmerGrid`, or 0.21 and above: set the path for `ElmerSolver_mpi` instead of `ElmerSolver` to make Elmer use all available CPU cores.
:
:

Elmer preferences dialog menu showing fields to locate important Elmer binaries on Windows OS

You are ready to use Elmer in FreeCAD.

## Usage

1. Switch to the FEM Workbench
2. Create an Analysis container.
3. There are several ways to invoke the command:

  - Press the Solver Elmer button.
  - Select the **Solve → Solvers →  Solver Elmer** option from the menu.
  - Use the keyboard shortcut: S then E.

4. Optionally, edit the parameters for the solver in the Property View Data tab of the SolverElmer object in the model Tree View.
5. Add equation(s) defining the physical problem and quantities to be calculated.
6. Double-click on the  SolverElmer object to prepare an analysis run.
:
:

Dialog box to run an Elmer analysis
7. Optionally, check the Working directory box, click Write and Edit to edit the *case.sif* input file before submitting an analysis.
8. Optionally, select the **Simulation type** (Scanning, Steady State or Transient).
9. Click Run to start the analysis.

Note: A successful analysis will require at least a Model (2D or 3D), a Material (Fluid or Solid), a Mesh, Equations and Boundary conditions.

### Equations

- To perform the analysis of a particular physical behavior, an Equation must be used (Flow, Heat, Electrostatics…)
- Disambiguation: The term *Equation* is used in FreeCAD to describe the different physical mechanisms, the term *Solver* is used in all Elmer documents. Thus when using in FreeCAD the "Flow Equation", in reality Elmer uses the "Flow Solver" to find a solution to the Navier-Stokes equation.
- One or several equations can be used at once with Elmer by simply adding the equation object under the SolverElmer object, thus performing multi-physics analyses:

1. Click on the  SolverElmer object in the model Tree View
2. Select one or several of the available equations:

  - Deformation equation
  - Elasticity equation
  - Electricforce equation
  - Electrostatic equation
  - Flow equation
  - Flux equation
  - Heat equation
  - Magnetodynamic equation
  - Magnetodynamic 2D equation
  - Static current equation - introduced in 1.1

### Solver Settings

- Depending on the used equations, you must change the default solver settings. They are explained in the Elmer solver settings.
- The solver will by default perform a steady-state simulation. To perform a transient simulation (how the model behaves/develops over time) see the section *Timestepping (transient analyses)* in the Elmer solver settings.

### Visualization

The Elmer solver results are output in result pipeline objects. (Result objects are not possible.)

introduced in 0.21:

For transient analyses you get a result pipeline for every output time step. To edit all of them at once, select them in the Tree View and set the parameters in the Property View. To make animations of the temporal progression, the best method is currently to:

- Hide the view of the first time result.
- Select an object of your choice in the Tree View, but not a pipeline object.
- Hover with the mouse over the pipelines.

The result is an animation like this:

## Notes

- **Important**: in order to get sensible results and to be able to exchange the Elmer input files (named *case.sif*) with others, all values in the input files must be in SI units.

  - FreeCAD FEM writes the Elmer case file in SI(m) system and results are also presented in the same unit system, so stresses are in Pascals, displacements in meters and so on.

- Parameters for the Solver and for the Equations are independently set through the Property View Data tab of their respective objects in the Tree View.
- Each equation will have a priority, for example, if trying see the effect of a convective flow of hot air, the equation for Flow should be solved with higher priority than Heat, otherwise the solver will first solve Heat through conduction and then Flow.
- 2D vs 3D cases: Elmer can be used to solve both 2D and 3D cases. However, when defining a 2D case, the faces need to be mapped in the XY-plane of FreeCAD, otherwise the solver will try to compute a 3D case on a face, and normal vectors will be under-defined. Further information can be found in the FreeCAD forums: https://forum.freecad.org/viewtopic.php?f=18&t=48175

## Documentation

The following link gives access to the full documentation for Elmer. This includes the manuals as well as tutorials. Note that documentation and files appended with "gui" generally concern the usage of the Elmer GUI and not the FreeCAD implementation of Elmer.

Solver CalculiX Solver Mystran FEM FEM

- New Analysis

- **Materials:** Solid Material, Fluid Material, Non-Linear Mechanical Material, Reinforced Material (Concrete); Material Editor

- **Element Geometry:** Beam Cross Section, Beam Rotation, Shell Plate Thickness, Fluid Section for 1D Flow

---

- **Electromagnetic Boundary Conditions:** Electromagnetic Boundary Condition, Current Density Boundary Condition, Magnetization Boundary Condition, Electric Charge Density

- **Fluid Boundary Conditions:** Initial Flow Velocity Condition, Initial Pressure Condition, Flow Velocity Boundary Condition

- **Geometrical Analysis Features:** Plane Multi-Point Constraint, Section Print Feature, Local Coordinate System

- **Mechanical Boundary Conditions and Loads:** Fixed Boundary Condition, Rigid Body Constraint, Displacement Boundary Condition, Contact Constraint, Tie Constraint, Spring Boundary Condition, Force Load, Pressure Load, Centrifugal Load, Gravity Load

- **Thermal Boundary Conditions and Loads:** Initial Temperature, Heat Flux Load, Temperature Boundary Condition, Body Heat Source

- **Overwrite Constants:** Constant Vacuum Permittivity

---

- **Mesh:** Mesh From Shape by Netgen, Mesh From Shape by Gmsh, Mesh Refinement, Mesh Group, Erase Elements, FEM Mesh to Mesh; **GMSH Refinements:** Distance-Based Refinement, 2D Boundary Layer, Shape-Based Refinement, Manipulate Refinement, Advanced Refinement Types, Structured Transfinite Curve, Structured Transfinite Surface, Structured Transfinite Volume

- **Solve:** Solver CalculiX, Solver Elmer, Solver Mystran, Solver Z88; **Mechanical Equations:** Elasticity Equation, Deformation Equation; **Electromagnetic Equations:** Electrostatic Equation, Electricforce Equation, Magnetodynamic Equation, Magnetodynamic 2D Equation, Static Current Equation; Flow Equation, Flux Equation, Heat Equation, Solver Job Control, Run Solver

- **Results:** Purge Results, Show Result, Apply Changes to Pipeline, Post Pipeline From Result, Pipeline Branch, Warp Filter, Scalar Clip Filter, Function Cut Filter, Region Clip Filter, Contours Filter, Glyph Filter, Line Clip Filter, Stress Linearization Plot, Data at Point Clip Filter, Calculator Filter; **Filter Functions:** Plane, Sphere, Cylinder, Box; **Data Visualizations:** Create Lineplot, Create Histogram, Create Table

- **Utilities:** Clipping Plane on Face, Remove All Clipping Planes, FEM Examples

---

- **Context Menu:** Clear FEM Mesh, Clear Mesh Groups, Display Mesh Info

- **Additional:** Preferences; FEM Install, FEM Mesh, FEM Solver, FEM CalculiX, FEM Concrete; FEM Element Types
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
