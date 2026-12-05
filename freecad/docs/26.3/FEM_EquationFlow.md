# FEM EquationFlow
<!-- source: https://wiki.freecad.org/FEM_EquationFlow | version: 26.3 | category: User_Documentation -->

Static Current Equation Flux Equation FEM

| FEM EquationFlow |
| Menu location |
|---|
| Solve → Flow Equation |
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

This equation calculates viscous fluid flows using the Navier-Stokes equations.

For information about the math of the equation, see the Elmer models manual, section *Navier-Stokes Equations*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Flow Equation button.
  - Select the **Solve →  Flow Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The flow equation provides these special settings:

- Data**Div Discretization**: To be set to *true* for incompressible flow for more stable discretization when the Reynolds number increases.
- Data**Flow Model**: The flow model that should be used. The default *Full* includes convection and time derivative terms in the model. *No convection* switches off the convection terms and the *Stokes* model switches off the convection terms and the (explicit) time derivative terms.
- Data**Gradp Discretization**: If set to *true* pressure Dirichlet boundary conditions can be used. Also the mass flux is available as a natural boundary condition.
- Data**Variable**: Optional only for calculations in 2D: You can change the default of *3* to *2*.
**Note**: In this case none of the flow velocity boundary conditions can have a specified z-component.

Equation:

- Data**Convection**: The type of convection to be used in the Heat equation.
**Note**: For thermal flows it must be set to *Computed* (the default).
- Data**Magnetic Induction**: If set to *true* the magnetic induction equation will be solved along with the Navier-Stokes equations.

### Notes for Convergence

If the solver results do not converge, you can try these things (in the given order):

1. Reduce the Data**Relaxation Factor**, see the nonlinear system settings.
2. Increase the value for Data**Nonlinear Newton After Iterations**, see the nonlinear system settings.
3. Reduce the number of CPU cores used, see the FEM preferences.
4. Increase the mesh density (make it more fine).

## Analysis Feature Information

The flow equation takes the following analysis features into account if they are set:

- Flow velocity boundary condition
- Initial flow velocity condition
- Pressure load
- Initial pressure condition (introduced in 0.21)

### Notes

- Except for calculations in 2D, for all above boundary conditions it is important that they act on a face or body. Boundary conditions for 3D set to lines or vertices are not recognized by the Elmer solver.
- Since Pressure load can only be set to faces, pressure loads cannot be used for calculations in 2D.
- If there is no Pressure load set, Initial pressure condition will only be taken into account if Data**Gradp Discretization** is set to *true*.

## Results

The results are the velocity in m/s and the pressure in Pa. If there is no Initial pressure condition and Pressure load given, the resulting pressure will be relative not absolute. Since pressure must act on a face, absolute pressure results cannot be obtained in 2D simulations.

Static Current Equation Flux Equation FEM FEM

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
