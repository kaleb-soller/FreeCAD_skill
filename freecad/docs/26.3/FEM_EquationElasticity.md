# FEM EquationElasticity
<!-- source: https://wiki.freecad.org/FEM_EquationElasticity | version: 26.3 | category: User_Documentation -->

Solver Z88 Deformation Equation FEM

| FEM EquationElasticity |
| Menu location |
|---|
| Solve → Mechanical Equations → Elasticity Equation |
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
| Deformation equation, FEM tutorial |
|  |

## Description

This equation describes the mechanical properties of solid bodies.

For information about the math of the equation, see the Elmer models manual, section *Linear Elasticity*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Elasticity Equation button.
  - Select the **Solve → Mechanical Equations →  Elasticity Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

**Note**: For analyses of nonlinear elasticity you must use the Deformation equation (introduced in 0.21). The Elasticity equation is only for linear elasticity.

**Note**: If you use more than one CPU core for the solver (introduced in 0.21), you cannot use the default solver settings. However, using just one CPU and the default solver settings is in many cases faster than using several CPUs because the elasticity solver is only fast when Data**Linear Solver Type** is set to *Direct* (the default, described here). For multi-CPU solving one can only use the Data**Linear Direct Method** *MUMPS*. However, MUMPS is not freely available as a direct download.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The elasticity equation provides these special settings:

- Data**Calculate Pangle**: If the principal angles should be calculated.
- Data**Calculate Principal**: If all stresses should be calculated.
- Data**Calculate Strains**: If strains will be calculated. This will also calculate the stresses, even if Data**Calculate Principal** or Data**Calculate Stresses** is `false`.
- Data**Calculate Stresses**: If stresses should be calculated. Compared to Data**Calculate Principal** the Tresca yield criterion and the principal stress will not be calculated.
- Data**Constant Bulk System**: See the Elmer manual for more info.
- Data**Displace Mesh**: If mesh can be deformed. This is by default `true` and must be set to `false` for eigenfrequency analyses.
- Data**Fix Displacement**: If displacements or forces are set. thereby Data**Model Lumping** is automatically used.
- Data**Geometric Stiffness**: Considers the geometric stiffness of the body.
- Data**Incompressible**: Computation of incompressible material in connection with viscoelastic Maxwell material and a custom Data**Variable**.
- Data**Maxwell Material**: Compute the viscoelastic material model.
- Data**Model Lumping**: Uses model lumping.
- Data**Model Lumping Filename**: File to save the results from the model lumping.
- Data**Stability Analysis**: If `true` Data**Eigen Analysis** becomes a stability analysis (buckling analysis). Otherwise a modal analysis is performed.
- Data**Update Transient System**: See the Elmer manual for more info.
- Data**Variable**: The variable for the elasticity equation. Only change this if Data**Incompressible** is set to `true` in accordance to the Elmer manual.

Eigenvalues:

- Data**Eigen Analysis**: If an eigen analysis should be performed (calculation of eigenmodes and eigenfrequencies).
- Data**Eigen System Complex**: Should be `true` if the eigen system is complex. it must be `false` for a damped eigen value analyses.
- Data**Eigen System Compute Residuals**: Computes residuals of the eigen value system.
- Data**Eigen System Damped**: Set a damped eigen analysis. Can only be used if Data**Linear Solver Type** is *Iterative*.
- Data**Eigen System Select**: Selection of which eigenvalues are computed. Note that the selection of *Largest** cause an infinite run for recent Elmer solver (as of August 2022).
- Data**Eigen System Tolerance**: Convergence tolerance for iterative eigensystem solve. The default is 100 times the Data**Linear Tolerance**.
- Data**Eigen System Values**: The number of the highest eigenmode that should be calculated.

Equation:

- Data**Plane Stress**: Computes solution according to the plane stress situation. Applies only for 2D geometry.

## Analysis Feature Information

The elasticity equation takes the following analysis features into account if they are set:

- Fixed boundary condition
- Displacement boundary condition
- Force load
- Initial temperature condition
- Pressure load
- Gravity load
- Spring

### Note

- Except for calculations in 2D, for all the above analysis features it is important that they act on a face. Features in 3D set to lines or vertices are not recognized by the Elmer solver.

## Eigenmode Analysis

To perform an eigenmode analysis (calculation if the eigenmodes and eigenfrequencies), you need to

1. Set Data**Eigen Analysis** to `true`
2. Set Data**Displace Mesh** to `false`
3. Set Data**Eigen System Values** to the highest number of eigenmodes you are interested in. The smaller this number the shorter the solver runtime since higher modes can be omitted from computation.
4. Add a fixed boundary condition and set at least one face of the body as fixed.
5. Run the solver.

It is highly recommended to use Data**Linear Solver Type** set to *Direct* (the default) because this is much faster and the results are more accurate.

## Buckling Analysis

To perform a buckling analysis, you need to do the same as for an Eigenmode Analysis, and additionally:

- Set Data**Stability Analysis** to `true`

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings was set to `true`, only the displacement is calculated. Otherwise also the corresponding results will be available. If Data**Eigen Analysis** was set to `true` all results will be available for every calculated eigenmode.

If Data**Eigen Analysis** was set to `true`, the eigenfrequencies are output at the end of the solver log in the solver dialog and also in the document **SolverElmerOutput** that will be created in the Tree View after the solver has finished.

**Note:** The eigenmode displacement d→ vector has an arbitrary value since the result is

d→=c⋅u→

whereas u→ is the eigenvector and c is a complex number.

Solver Z88 Deformation Equation FEM FEM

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
