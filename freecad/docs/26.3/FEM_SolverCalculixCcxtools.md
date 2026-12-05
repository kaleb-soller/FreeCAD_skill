# FEM SolverCalculixCcxtools
<!-- source: https://wiki.freecad.org/FEM_SolverCalculixCcxtools | version: 26.3 | category: User_Documentation -->

FEM Mesh to Mesh Solver Elmer FEM

| FEM SolverCalculixCcxtools |
| Menu location |
|---|
| Solve → Solvers → Solver CalculiX |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| 1.0 and below: SX 1.1 and above: SC |
| Introduced in version |
|---|
| - |
| See also |
|---|
| FEM tutorial |
|  |

## Description

Enables usage of the CalculiX solver. It may be used for:

1. Setting analysis parameters
2. Selecting working directory
3. Running the CalculiX solver

introduced in 1.1: If the **Result object** CalculiX FEM preference is enabled, a refactored CalculiX solver object is added to the Analysis container by this command. It has a redesigned task panel (works like task panels of the meshers - press Apply to run the analysis), doesn't generate the CCX_Results objects (only the results pipeline is generated) and supports electrostatic analyses.

## Usage

1. A CalculiX SolverCcxTools (legacy ccx solver) or SolverCalculiX (refactored ccx solver) object is created automatically with the creation of an Analysis container if CalculiX is selected as the default solver in the General FEM preferences.
To create it manually, do one of the following:

  - Press the Solver CalculiX button.
  - Select **Solve → Solvers →  Solver CalculiX** from the menu.
  - Press the shortcut keys:

    - 1.0 and below: S X
    - 1.1 and above: S C

2. Optionally change the properties of the  SolverCcxTools (legacy ccx solver) or  SolverCalculiX (refactored ccx solver) object in the Property View.
3. Double click on the  SolverCcxTools or  SolverCalculiX solver object.
4. Select the **Analysis type**.
5. For legacy ccx solver:

  - Click the Write .inp file button.
  - Optionally, click the Edit .inp file button to display and edit the CalculiX input file manually before running the analysis. In that case it can be useful to set the Data**Split Input Writer** property to `true`.
  - Click the Run CalculiX button.

6. For refactored ccx solver:

  - Optionally, check the Working directory box, click Write and Edit to edit the input file before submitting an analysis.
  - Click Run to start the analysis.

## Properties

This section has been updated for version 26.3.

Default values can be set in the menu **Edit → Preferences → FEM → CalculiX**

- Data**Analysis Type**:

  - static - static stress analysis
  - frequency - modal (natural frequency) analysis
  - thermomech - thermo-mechanical analysis
  - check - no calculation, performs input deck checks
  - buckling - linear buckling analysis
  - electromagnetic - electromagnetic analysis (available only for the refactored CalculiX solver object) introduced in 1.1

- Data**Automatic Incrementation**:

  - true - incrementation control will be automatic
  - false - automatic incrementation control will be switched off by the DIRECT parameter

- Data**Buckling Accuracy** - introduced in 1.1: defines the accuracy of buckling eigenvalue evaluation. In most cases it can be left with the default value (0.01) but sometimes it might be necessary to lower it (e.g. to 0.0001) to capture the first eigenvalue.

- Data**Displace Mesh** - introduced in 26.3: displays true scale deformation of the mesh in the results pipeline without the need for the Warp filter (available only for the refactored CalculiX solver object)

- Data**Eigenmode High Limit**: Eigenvalues above this limit will not be calculated; **Note**: if eigenvalues of the model are above the high limit, CalculiX will finish without output

- Data**Eigenmode Low Limit**: Eigenvalues below this limit will not be calculated

- Data**Eigenmodes Count**: number of lowest eigenmodes to be calculated

- Data**Electromagnetic Mode** - introduced in 1.0: type of the electromagnetic analysis, available only with the refactored CalculiX solver object

  - electrostatic - electrostatic analysis

- Data**Exclude Bending Stiffness** - introduced in 1.1:

  - true - shell elements are replaced with membrane elements and beam elements are replaced with truss elements
  - false - shell and beam elements are used

- Data**Geometric Nonlinearity**:

  - linear - linear analysis will be performed if the model does not contain nonlinear material
  - nonlinear - nonlinear analysis will be performed

- Data**Increments Maximum**: maximum number of increments after which the job will be stopped.

- Data**Iterations Control Parameter Cutb**: defines the second line of CalculiX's advanced iteration parameters (cutback factors). Used if Data**Iterations Control Parameter Time Use** is set to *true*.

- Data**Iterations Control Parameter Field** - introduced in 26.3: defines CalculiX's advanced field parameters (convergence criteria). Used if Data**Iterations Control Parameter Time Use** is set to *true*.

- Data**Iterations Control Parameter Iter**: defines the first line of CalculiX's advanced iteration parameters (numbers of iterations/cutbacks). Used if Data**Iterations Control Parameter Time Use** is set to *true*.

- Data**Iterations Control Parameter Time Use**

  - true - activates Data**Iterations Control Parameter Cutb**, Data**Iterations Control Parameter Iter** and (introduced in 26.3) Data**Iterations Control Parameter Field**
  - false

- Data**Material Nonlinearity**:

  - linear - only linear material properties will be included in the analysis
  - nonlinear - nonlinear material properties will be used from Nonlinear mechanical material object

- Data**Matrix Solver Type**: type of the solver to solve equation system inside finite element analysis. It may significantly affect calculation speed and memory demands. Suitability depends on your finite element model and available hardware

  - default - automatically selects matrix solver depending on the available solvers (typically it is Spooles)
  - introduced in 1.0: pastix - one of the fastest solvers (along with Pardiso), available (and default) in official builds since ccx 2.18, may still cause occasional issues
  - introduced in 1.0: pardiso - one of the fastest solvers (along with PaStiX) but not open-source, requires a different build of CalculiX (ccx_dynamic) and additional libraries not provided with FreeCAD, more reliable than PaStiX
  - spooles - direct solver with the support of multiple CPUs. The number of CPUs needs to be set in the preferences at *Solver defaults → Number of CPU's to use*.
  - iterativescaling - iterative solver with the lowest memory demands, suitable if the model contains mostly 3D elements
  - iterativecholesky - iterative solver with preconditioning with and with low memory demands, suitable if the model contains mostly 3D elements

- Data**Model Space** - introduced in 1.0: switches between 3D and 2D analyses, the latter require surface geometry on the XY-plane (on the right of the Y-axis in the axisymmetric case) with thickness definition (value ignored in the axisymmetric case) and proper boundary conditions (displacement boundary condition with degrees of freedom X and Y has to be used instead of fixed boundary condition) and in-plane loads applied to edges. CalculiX's 2D elements can be used not only for mechanical but also thermal, coupled and electromagnetic analyses.

  - 3D - three-dimensional solid/shell/beam elements are used
  - plane stress - plane stress 2D solid elements are used
  - plane strain - plane strain 2D solid elements are used
  - axisymmetric - axisymmetric 2D solid elements are used

- Data**Output 3d**: note that CalculiX internally expands 1D and 2D elements into 3D elements to accomplish finite element analysis

  - true - resulting mesh will contain 1D and 2D elements expanded to 3D elements
  - false - results of 1D and 2D elements will be averaged to the nodes of the original 1D or 2D mesh (i.e. a purely bent beam will show 0 nodal stresses due to averaging)

- Data**Output Frequency** - introduced in 1.0: defines the frequency of results writing in increments (the default setting of 1 means that the results are written every increment, setting 2 would save the results every 2 increments and so on), particularly useful for nonlinear and transient simulations, helps reduce the clutter in the tree since currently a pair of results objects (CCX_Results and Pipeline_CCX_Results) is created for each results frame

- Data**Pastix Mixed Precision**:

  - false - mixed precision is not used by the PaStiX solver
  - true - mixed precision is used by the PaStiX solver, may cause issues with results in some cases

- Data**Reduced Integration** - introduced in 26.3:

  - true - uses hexahedral, quadrilateral or beam elements with reduced integration, in the case of beams they are required when pipe section is used and to obtain accurate results with plasticity
  - false - uses regular (fully-integrated) hexahedral, quadrilateral or beam elements

- Data**Split Input Writer**:

  - false - write whole input into one *.inp file to be used by CalculiX solver
  - true - split solver inputs into more *.inp files, that can clarify manual editing

- Data**Thermo Mech Steady State**:

  - true - steady state thermo-mechanical analysis
  - false - transient thermo-mechanical analysis

- Data**Thermo Mech Type** - introduced in 1.0:

  - coupled - coupled thermo-mechanical analysis
  - uncoupled - uncoupled thermo-mechanical analysis
  - pure heat transfer - purely thermal analysis (**HEAT TRANSFER*)

- Data**Time Initial Increment**: suggested initial time increment for the analysis step, can be modified by the solver unless Automatic Incrementation is disabled and thus direct incrementation is used (then this is the increment size CalculiX will have to use)

- Data**Time Maximum Increment** - introduced in 1.0: maximum time increment size for the analysis step, not used if Automatic Incrementation is disabled and thus direct incrementation is used

- Data**Time Minimum Increment** - introduced in 1.0: minimum time increment for the analysis step, not used if Automatic Incrementation is disabled and thus direct incrementation is used

- Data**Time Period**: time period of the analysis step

- Data**Working Dir**: path to the working directory which will be used for CalculiX analysis files.

## Limitations

When running a CalculiX, you might end up with **error 4294977295**. This means you don't have enough RAM space. You have then 2 options:

1. reduce the number of mesh nodes, preferably by omitting geometry that is not absolutely necessary for your analysis
2. buy more RAM for your PC

## Notes

Original CalculiX documentation can be found at http://dhondt.de/ in the "ccx" paragraph.

## Scripting
FEM Mesh to Mesh Solver Elmer FEM FEM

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
