# FEM ConstraintCurrentDensity
<!-- source: https://wiki.freecad.org/FEM_ConstraintCurrentDensity | version: 26.3 | category: User_Documentation -->

Electromagnetic Boundary Condition Magnetization Boundary Condition FEM

| FEM ConstraintCurrentDensity |
| Menu location |
|---|
| Model → Electromagnetic Boundary Conditions → Current Density Boundary Condition |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.21 |
| See also |
|---|
| FEM EquationMagnetodynamic, FEM EquationMagnetodynamic2D |
|  |

| Solvers |
|---|
| Elmer |

## Description

Creates a FEM boundary condition for the current density. To be used together with the Magnetodynamic, Magnetodynamic 2D and Static current equations.

Current density boundary condition in the Joule heating of a wire FEM Example

## Usage

1. There are several ways to invoke the command:

  - Press the Current Density Boundary Condition button.
  - Select the **Model → Electromagnetic Boundary Conditions →  Current Density Boundary Condition** option from the menu.

2. 1.1 and above: Select a mode:

  - *Custom* - select and specify current density components.
  - *Normal* - specify normal current density value.

3. Press the Add button.
4. In the 3D View select the object the boundary condition should be applied to. introduced in 1.1: To remove objects from the selection, press the Remove button.

## Options

The dialog offers the following settings:

- **Mode** - introduced in 1.1: To choose between Custom (selected directions) and Normal (normal direction) mode.
- **Current density_*_1**: The real/imaginary part of the current density in x-direction in A/m².
 For other coordinate systems than Cartesian 3D, this will be the first coordinate of the system instead of x.
- **Current density_*_2**: The real/imaginary part of the current density in y-direction in A/m².
 For other coordinate systems than Cartesian 3D, this will be the second coordinate of the system instead of y.
- **Current density_*_3**: The real/imaginary part of the current density in z-direction in A/m².
 For other coordinate systems than Cartesian 3D, this will be the third coordinate of the system instead of z. If the coordinate system has no third coordinate, this setting will be ignored.
- **Enable current density_***: Whether the corresponding parameter is enabled or disabled (assumed as unknown by the solver). introduced in 1.1
- **Normal current density_***: The real/imaginary part of the current density normal to boundary in A/m². introduced in 1.1

Electromagnetic Boundary Condition Magnetization Boundary Condition FEM FEM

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
