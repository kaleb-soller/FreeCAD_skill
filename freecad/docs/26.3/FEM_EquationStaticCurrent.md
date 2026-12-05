# FEM EquationStaticCurrent
<!-- source: https://wiki.freecad.org/FEM_EquationStaticCurrent | version: 26.3 | category: User_Documentation -->

Magnetodynamic 2D Equation Flow Equation FEM

| FEM EquationStaticCurrent |
| Menu location |
|---|
| Solve → Electromagnetic Equations → Static Current Equation |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.1 |
| See also |
|---|
| Electrostatic potential boundary condition, Current density boundary condition, Heat equation |
|  |

## Description

This equation performs static current conduction analyses. It solves the electrostatic potential in a conducting medium, allowing volume currents and electric power loss (Joule heating) to be derived.

For information about the math of the equation, see the Elmer models manual, section *Static Current Conduction*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Static Current Equation button.
  - Select the **Solve → Electromagnetic Equations →  Static Current Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The static current equation provides these special settings:

- Data**Calculate Joule Heating**: Calculates the Joule heating.
- Data**Calculate Nodal Heating**: Calculates the nodal heating that can be used to couple the heat equation optimally when using conforming finite element meshes.
- Data**Calculate Volume Current**: Calculates the volume current.
- Data**Constant Weights**: Turns constant weighting on for the results.
- Data**Current**: Current control value.
- Data**Current Control**: Apply current control with the desired current.
- Data**Heat Source**: Use Joule heating as a heat source in combination with heat equation.
- Data**Power**: Power control value.
- Data**Power Control**: Apply power control with the desired heating power.

## Analysis Feature Information

The static current equation takes the following analysis features into account if they are set:

- Electrostatic potential boundary condition
- Current density boundary condition

### Note

Except for calculations in 2D, for electrostatic potential boundary conditions it is important that they act on a face or body. Boundary conditions in 3D set to lines or vertices are not recognized by the Elmer solver.

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings was set to *true*, only the electric potential is calculated. Otherwise also the corresponding results will be available.

The possible results are:

- Joule heating in W/m3
- Nodal Joule heating in W
- Volume current in A/m2
- Potential in V

Magnetodynamic 2D Equation Flow Equation FEM FEM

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
