# FEM EquationFlux
<!-- source: https://wiki.freecad.org/FEM_EquationFlux | version: 26.3 | category: User_Documentation -->

Flow Equation Heat Equation FEM

| FEM EquationFlux |
| Menu location |
|---|
| Solve → Flux Equation |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| *None* |
|  |

## Description

This equation is used to calculate the fluxes resulting usually from Poisson kind of equations. These include the Heat equation and the Electrostatic equation.

For information about the math of the equation, see the Elmer models manual, section *Flux Computation*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Flux Equation button.
  - Select the **Solve →  Flux Equation** option from the menu.

4. To include the required boundary conditions, do one of the following:

  - Invoke the FEM EquationHeat command.
  - Invoke the FEM EquationElectrostatic command.

5. When using an electrostatic equation, change the property Data**Flux Coefficient** to *None*. and the property Data**Flux Variable** to *Potential*.
6. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The flux equation provides these special settings:

- Data**Average Within Materials**: If `true`, continuity is enforced within the same material in the discontinuous Galerkin discretization using the penalty terms of the discontinuous Galerkin formulation.
- Data**Calculate Flux**: Calculates the flux vector.
- Data**Calculate Flux Abs**: Calculates the absolute of the flux vector. Requires that Data**Calculate Flux** is `true`.
- Data**Calculate Flux Magnitude**: Computes the magnitude of the vector field. Requires that Data**Calculate Flux** is `true`.
Basically it is the same as Data**Calculate Flux Abs** but this requires less memory because it solves the matrix equation only once. The downside is that negative values may be introduced.
- Data**Calculate Grad**: Calculates the gradient of the flux.
- Data**Calculate Grad Abs**: Calculates the absolute flux gradient. Requires that Data**Calculate Grad** is `true`.
- Data**Calculate Grad Magnitude**: Computes the magnitude of the vector field. Requires that Data**Calculate Grad** is `true`.
Basically it is the same as Data**Calculate Grad Abs** but this requires less memory because it solves the matrix equation only once. The downside is that negative values may be introduced.
- Data**Discontinuous Galerkin**: For discontinuous fields the standard Galerkin approximation enforces continuity which may be unphysical. As a remedy for this, set this property to `true`. Then the result may be discontinuous and may even be visualized as such.
- Data**Enforce Positive Magnitude**: If `true`, the negative values of the computed magnitude fields are set to zero.
- Data**Flux Coefficient**: Name of the proportionality coefficient to compute the flux.
- Data**Flux Variable**: Name of the potential variable used to compute the gradient.

## Analysis Feature Information

The flux equation does not have its own boundary conditions. It takes the boundary conditions from the Heat equation or the Electrostatic equation.

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings was set to `true`, nothing is calculated. Otherwise the corresponding results will also be available.

The resulting flux is either the heat flux in W/m2 (misleadingly named "temperature flux") or the potential flux in W/m2 (A⋅V/m2).

Flow Equation Heat Equation FEM FEM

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
