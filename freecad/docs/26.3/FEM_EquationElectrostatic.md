# FEM EquationElectrostatic
<!-- source: https://wiki.freecad.org/FEM_EquationElectrostatic | version: 26.3 | category: User_Documentation -->

Deformation Equation Electricforce Equation FEM

| FEM EquationElectrostatic |
| Menu location |
|---|
| Solve → Electromagnetic Equations → Electrostatic Equation |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| FEM Electricforce equation, FEM Example Capacitance Two Balls |
|  |

## Description

This equation performs electrostatic analyses using Gauss' law.

For information about the math of the equation, see the Elmer models manual, section *Electrostatics*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Electrostatic Equation button.
  - Select the **Solve → Electromagnetic Equations →  Electrostatic Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The electrostatic equation provides these special settings:

- Data**Calculate Capacitance Matrix**: Calculates the capacitance matrix. The matrix contains the point charges of the mesh knots.
- Data**Calculate Electric Energy**: Calculates the electric potential energy.
- Data**Calculate Electric Field**: Calculates the electric field.
- Data**Calculate Electric Flux**: Calculates the electric flux.
- Data**Calculate Surface Charge**: Calculates the surface charge.
- Data**Capacitance Matrix Filename**: File in which the capacitance matrix is being saved. It is only used if Data**Calculate Capacitance Matrix** is set to *true*.
- Data**Constant Weights**: If constant weighting for results is used.
- Data**Potential Difference**: Potential difference in Volt for which the capacitance is calculated. It is only used if Data**Calculate Capacitance Matrix** is set to *false*. Therefore in fact this setting specifies the voltage between the electrodes of a simple capacitor. Note that the given voltage has to be consistent with the potentials defined in the boundary conditions.

## Analysis Feature Information

The electrostatic equation takes the following analysis features into account if they are set:

- Electrostatic potential boundary condition
- Electric charge density - introduced in 1.1
- Constant vacuum permittivity

### Note

Except for calculations in 2D, for electrostatic potential boundary conditions it is important that they act on a face or body. Boundary conditions in 3D set to lines or vertices are not recognized by the Elmer solver.

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings was set to *true*, only the electric force density and the electric potential are calculated. Otherwise also the corresponding results will be available.

The possible results are:

- Electric energy density in J/m3
- Electric field in V/m
- Electric flux in A⋅s/m2
- Electric force density in N/m2
- Potential in V
- Potential loads in C

Deformation Equation Electricforce Equation FEM FEM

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
