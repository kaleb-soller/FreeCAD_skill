# FEM EquationMagnetodynamic2D
<!-- source: https://wiki.freecad.org/FEM_EquationMagnetodynamic2D | version: 26.3 | category: User_Documentation -->

Magnetodynamic Equation Static Current Equation FEM

| FEM EquationMagnetodynamic2D |
| Menu location |
|---|
| Solve → Electromagnetic Equations → Magnetodynamic 2D Equation |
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
| Magnetodynamic equation |
|  |

## Description

This equation performs analyses using a 2D version of the Maxwell's equations when the unknown is the z-component (or φ-component).

For information about the math of the equation, see the Elmer models manual, section *Computation of Magnetic Fields in 2D*.

For more general analyses in 3D using Maxwell's equations, FreeCAD supports Elmer's Magnetodynamic equation. Nevertheless, if it is possible to perform the analysis in 2D, this is recommended since the math behind this is then simpler and the calculation time is therefore faster.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Magnetodynamic 2D Equation button.
  - Select the **Solve → Electromagnetic Equations →  Magnetodynamic 2D Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The magnetodynamic 2D equation provides these special settings:

- Data**Calculate Current Density**: Calculates the current density.
- Data**Calculate Electric Field**: Calculates the Electric vector field.
- Data**Calculate Elemental Fields**: Calculates the electromagnetic fields for every mesh element. This is useful to see discontinuities in meshes.
**Note**: at the moment, FreeCAD cannot display these results properly. Therefore, it is at the moment of no practical use.
- Data**Calculate Harmonic Loss**: Calculates the linear and quadratic harmonic power loss. See the Elmer models manual, section *Loss Estimation Using the Fourier Series* for details
- Data**Calculate Joule Heating**: Calculates the Joule heating.
- Data**Calculate Magnetic Strength**: Calculates the Magnetic field strength.
- Data**Calculate Maxwell Stress**: Calculates the Maxwell stress tensor field.
- Data**Calculate Nodal Fields**: Calculates the fields for every mesh node. The default is *true*. If no other Data**Calculate *** is set to *true*, it only calculates the magnetic flux density.
- Data**Calculate Nodal Forces**: Calculates the forces for every mesh node. The results can be used for further mechanical analysis.
- Data**Calculate Nodal Heating**: Calculates the Joule heating scalar field for every mesh node.
- Data**Frequency**: The harmonic actuation frequency. It is only used if Data**Is Harmonic** is set to *true*.
- Data**Is Harmonic**: If the driving force is harmonically actuated (AC current). If set to *true*, Data**Frequency** must have a value > 0.

## Analysis Feature Information

The magnetodynamic 2D equation takes the following analysis features into account if they are set:

- Electrostatic potential boundary condition
- Current density boundary condition
- Magnetization boundary condition
- Constant vacuum permittivity

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings were set to *true*, only the electric potential (called **av** in the results) is calculated. Otherwise, the corresponding results will also be available.

The possible results are:

- Current density in A/m2
- Electric field vector values in V/m
- Harmonic power loss in W
- Magnetic flux density in T
- Maxwell stress tensor values in As/m3
- Magnetic field strength in A/m
- Nodal force in N
- Joule heating in J
- Potential in V

## Notes

- Despite the name, the Magnetodynamic equation can be used to perform magnetostatic analyses.
- To properly use this equation, it's also necessary to have the surface model contained strictly on the XY plane and to choose a proper 2D coordinate system for the Elmer solver (typically Cartesian 2D).

Magnetodynamic Equation Static Current Equation FEM FEM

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
