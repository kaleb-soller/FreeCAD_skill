# FEM EquationMagnetodynamic
<!-- source: https://wiki.freecad.org/FEM_EquationMagnetodynamic | version: 26.3 | category: User_Documentation -->

Electricforce Equation Magnetodynamic 2D Equation FEM

| FEM EquationMagnetodynamic |
| Menu location |
|---|
| Solve → Electromagnetic Equations → Magnetodynamic Equation |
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
| Magnetodynamic 2D equation |
|  |

## Description

This equation performs analyses using the Maxwell's equations.

For information about the math of the equation, see the Elmer models manual, section *Computation of Magnetic Fields in 3D*.

If it is possible to calculate in 2D, simpler math can be used, resulting in faster solving times. For 2D, FreeCAD supports therefore Elmer's Magnetodynamic 2D equation.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Magnetodynamic Equation button.
  - Select the **Solve → Electromagnetic Equations →  Magnetodynamic Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.
5. It is recommend to set in the Linear System solver settings the Data**Linear Iterative Method** to **BiCGStabl **, the Data**BiCGstabl Degree** to **4** and Data**Linear Preconditioning** to **None**. This assures the equation can be solved in most cases. If so, these parameters can be changed if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The magnetodynamic equation provides these special settings:

### Linear System

- Data**Linear System Refactorize**: Refactorizes the system matrix.

### Magnetodynamic

- Data**Automated Source Projection BCs**: See Elmer Elmer models manual, section *Computation of Magnetic Fields in 3D* for info.
- Data**FixInput Current Density**: Ensures divergence-freeness of current density.
- Data**Frequency**: The harmonic actuation frequency. It is only used if Data**Is Harmonic** is set to *true*.
- Data**Is Harmonic**: If the driving force is harmonically actuated (AC current). If set to *true*, Data**Frequency** must have a value > 0.
- Data**Lagrange Gauge Penalization Coefficient**: See Elmer Elmer models manual, section *Computation of Magnetic Fields in 3D* for info.
- Data**Quadratic Approximation**: Enables second-order approximation of driving current.
**Note:** The default order of Gmsh meshes in FreeCAD is 2nd order. When using 2nd order meshes, it is mandatory to set this option to *true*. Otherwise, you will get this error: *ERROR:: GetEdgeBasis: Can't handle but linear elements, sorry.*
However, for most applications, a 1st order mesh is sufficient. An exception is the case when an Isocontour filter should be applied to visualize the results. In this case, using a 2nd order mesh and thus setting Data**Quadratic Approximation** to *true* is recommended.
- Data**Static Conductivity**: See Elmer Elmer models manual, section *Computation of Magnetic Fields in 3D* for info.
- Data**Use Lagrange Gauge**: See Elmer Elmer models manual, section *Computation of Magnetic Fields in 3D* for info.
- Data**Use Piola Transform**: Must be *True* if basis functions for edge element interpolation are selected to be members of optimal edge element family or if second-order approximation is used.
- Data**Use Tree Gauge**: See Elmer Elmer models manual, section *Computation of Magnetic Fields in 3D* for info. Will be ignored if Data**Use Piola Transform** is *true*.

### Results

- Data**Calculate Current Density**: Calculates the current density.
- Data**Calculate Electric Field**: Calculates the Electric vector field.
- Data**Calculate Elemental Fields**: Calculates the electromagnetic fields for every mesh element. This is useful to see discontinuities in meshes.
**Note**: at the moment, FreeCAD cannot display these results properly. Therefore, it is of no practical use at the moment.
- Data**Calculate Harmonic Loss**: Calculates the linear and quadratic harmonic power loss. See the Elmer models manual, section *Loss Estimation Using the Fourier Series* for details
- Data**Calculate Joule Heating**: Calculates the Joule heating.
- Data**Calculate Magnetic Strength**: Calculates the Magnetic field strength.
- Data**Calculate Maxwell Stress**: Calculates the Maxwell stress tensor field.
- Data**Calculate Nodal Fields**: Calculates the fields for every mesh node. The default is *true*. If no other Data**Calculate *** is set to *true*, it only calculates the magnetic flux density.
- Data**Calculate Nodal Forces**: Calculates the forces for every mesh node. The results can be used for further mechanical analysis.
- Data**Calculate Nodal Heating**: Calculates the Joule heating scalar field for every mesh node.

## Analysis Feature Information

The magnetodynamic equation takes the following analysis features into account if they are set:

- Electrostatic potential boundary condition
- Current density boundary condition
- Magnetization boundary condition
- Constant vacuum permittivity

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings were set to *true*, only the electric (called **av** in the results) potential is calculated. Otherwise, the corresponding results will also be available.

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

Electricforce Equation Magnetodynamic 2D Equation FEM FEM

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
