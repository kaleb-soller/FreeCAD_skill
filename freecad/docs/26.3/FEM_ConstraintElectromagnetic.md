# FEM ConstraintElectromagnetic
<!-- source: https://wiki.freecad.org/FEM_ConstraintElectromagnetic | version: 26.3 | category: User_Documentation -->

Fluid Section for 1D Flow Current Density Boundary Condition FEM

| FEM ConstraintElectromagnetic |
| Menu location |
|---|
| Model → Electromagnetic Boundary Conditions → Electromagnetic Boundary Condition |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| FEM capacitance example, FEM tutorial |
|  |

| Solvers |
|---|
| 1.0 and below: Elmer 1.1 and above: Elmer, CalculiX |

## Description

Creates a FEM boundary condition for electrostatic potential or (introduced in 26.3) magnetic flux density. To be used together with the Electrostatic, Electricforce, Magnetodynamic, Magnetodynamic2D or Static current equation.

introduced in 1.1: Works also with the refactored CalculiX solver object.

introduced in 26.3: Can also be used to apply a magnetic flux density boundary condition.

Electrostatic potential boundary condition in the capacitance of two spheres FEM Example

## Usage

1. There are several ways to invoke the command:

  - Press the Electromagnetic Boundary Condition button.
  - Select the **Model → Electromagnetic Boundary Conditions →  Electromagnetic Boundary Condition** option from the menu.

2. 1.1 and above: Select a boundary condition type and its parameters:

  - *Dirichlet* - select and specify *Potential* or *Electromagnetic Potential*. Optionally, set *Electric Infinity* (26.3 and above: *Far field*) and *Potential Constant*.
  - *Neumann* - specify *Electric Flux Density* or (introduced in 26.3) check *Magnetic flux density* and specify its vector components.

3. Optionally, define the *Capacitance Body*.
4. Press the Add button.
5. In the 3D View select the object the boundary condition should be applied to. introduced in 1.1: To remove objects from the selection, press the Remove button.

## Options

The dialog offers the following settings:

- **Boundary Condition**: To choose between Dirichlet (prescribed potential) and Neumann (prescribed electric flux density) boundary condition type. introduced in 1.1
- **Potential**: The electric potential in V.
- **Electromagnetic Potential**: To enable the input of the components of a potential vector field.

  - **x/y/z**: The real/imaginary part of the potential in x, y or z-direction in V. For other coordinate systems than Cartesian 3D, this will be the first, second or third coordinate of the system instead of x, y or z. If the coordinate system has no third coordinate, z will be ignored.
  - **x, y, z checkboxes**: To declare the corresponding potential as unknown for the solver.

- **Electric Infinity** (26.3 and above: **Far field**): Option to make a spherical approximation that the volume above the face extends to infinity.
- **Potential Constant**: Option to set a constant potential.
- **Electric Flux Density**: The electric flux density (electric displacement field *D*) in C/m^2. introduced in 1.1
- **Magnetic Flux Density** To enable the input of the components of a magnetic flux density in mT. introduced in 26.3

  - **x/y/z**: The real/imaginary part of the magnetic flux density in x, y or z-direction in mT. For other coordinate systems than Cartesian 3D, this will be the first, second or third coordinate of the system instead of x, y or z. If the coordinate system has no third coordinate, z will be ignored.
  - **x, y, z checkboxes**: To declare the corresponding magnetic flux density as unknown for the solver.

- **Capacitance Body**: Counter of the body (or face) with a capacitance.

## Notes

- The following are Elmer-specific features and won't work with CalculiX:

  - Capacitance Body
  - Electric Infinity (26.3 and above: Far field)
  - Potential Constant
  - introduced in 26.3: Magnetic Flux Density

Fluid Section for 1D Flow Current Density Boundary Condition FEM FEM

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
