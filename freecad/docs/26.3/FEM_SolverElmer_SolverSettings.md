# FEM SolverElmer SolverSettings
<!-- source: https://wiki.freecad.org/FEM_SolverElmer_SolverSettings | version: 26.3 | category: User_Documentation -->

This page describes the possible settings for solver Elmer.

# General

Elmer is a multiphysics solver. Therefore you can use several main equations to solve problems. The different equations are listed here.

There are solver settings, available for all equations. These are described here. Settings only available for a particular equation are described in the pages of the corresponding equation.

Elmer offers the solving types *steady-state* and *transient* and two main solving systems, linear system and nonlinear system. The nonlinear system is used for the Flow equation and Heat equation.

# Editing Settings

The solver settings can be found in the Property View after clicking on an equation in the Tree View. You can edit them there directly like any other property.

## Solver

### Coordinate System

The default coordinate system is *Cartesian 3D*. For some equations, not all coordinate systems can be can be used. This is noted on the Wiki pages of the corresponding equations.

### Timestepping (transient analyses)

**Note**: FreeCAD 0.20.x already provides the following settings but only the last time result is output. Starting with FreeCAD 0.21 you will get an output for the different times.

For transient analyses, the time steps need to be defined. This is done by the following settings:

- Data**BDFOrder**: Order for the method *BDF* (Backward Differentiation Formula). It is recommended to use the default of *2*.
- Data**Output Intervals**: An array of intervals. A solver result file will be output every interval time step. For example, if a result file should be output every third time step, set it to *3*. The array corresponds to the Data**Timestep Intervals**.
**Note:** The first result in every case will be created for the first time step. To get for example results after 25 % of the total time and if the last result should be the final time, set Data**Output Intervals** to *5* and Data**Timestep Intervals** to *21*. introduced in 0.21
- Data**Timestep Intervals**: An array of time intervals (number of timesteps). The solver will perform one time interval after another. For example, if the solver should calculate the first 10 seconds in steps of 0.1 second, then 50 seconds in steps of 1 second and then stop, you need to set the timestep intervals [100, 50] and the timestep size intervals [0.1, 1.0].
- Data**Timestep Sizes**: An array of timestep sizes. The time unit is second. The array corresponds to the Data**Timestep Intervals**.

**Notes:**

- To achieve the desired total time of a transient analysis, set the proper number and size of timesteps. For example, to simulate 50 seconds of a process in steps of 10 seconds, you need 5 such timesteps. Thus, set Timestep Intervals to [5] and Timestep Sizes to [10].
- Although the terms "times" and "seconds" are used, the times are actually solver progressions if the analysis is not time-dependent.

For information on how to visualize the results, see Elmer visualization.

### Type

- Data**Simulation type**: If the simulation is *Steady state*, *Transient* or just *Scanning*. Transient means the development over the solver time is calculated. See section Timestepping for the necessary settings.
- Data**Steady State Max Iterations**: The maximum number of steady-state solver runs.
- Data**Steady State Min Iterations**: The minimum number of steady-state solver runs.

## Equation

### Base

All equations have these properties:

- Data**Label**: Name of the equation in the Tree View.
- Data**Priority**: Number determining the priority of this equation to the other equations in the analysis. The equation with the highest number in the analysis will be solved as first. If two equations have the same priority number, the one that is first in the Tree View will be solved first.
- Data**Stabilize**: If set to *true*, the solver will use the stabilized finite element method when solving the heat equation with a convection term. If set to *false*, the Residual Free Bubble (RFB) stabilization is used instead. If convection dominates, stabilization must be used to successfully solve the equation.

### Linear System

This system has the following properties:

- Data**BiCGstabl Degree**: Polynomial degree for the iterative solver method *BiCGStabl *. This has only an effect if Data**Linear Solver Type** is *Iterative* and Data**Linear Iterative Method** is *BiCGStabl*. Starting with the default of 2 is recommended.
- Data**Idrs Parameter**: Parameter for the iterative solver method *Idrs *. This has only an effect if Data**Linear Solver Type** is *Iterative* and Data**Linear Iterative Method** is *Idrs*. Starting with the default of 2 is recommended. Setting the parameter to 3 might increase the solving speed a bit. For flow analyses the *Idrs* method is up to 30 % faster than the default *BiCGStab* method.
- Data**Linear Direct Method**: Method used for direct solving. This has only an effect if Data**Linear Solver Type** is *Direct*.
The possible methods are *Banded*, *MUMPS* and *Umpfpack*. Note that *MUMPS* usually needs to be installed before you can use it.
**Note**: when you use more than one CPU core for the solver (introduced in 0.21) only *MUMPS* can be used. MUMPS has to be installed manually to Elmer. It is only available as a download per request via email.
- Data**Linear Iterations**: Maximal number of iterations for an iterative solver run. This has only an effect if Data**Linear Solver Type** is *Iterative*.
- Data**Linear Iterative Method**: Method used for iterative solving. This has only an effect if Data**Linear Solver Type** is *Iterative*.
- Data**Linear Preconditioning**: Method used for the preconditioning. For info about preconditioning, see this presentation (page 8) from Elmer.
- Data**Linear Solver Type**: If the solving is done *Direct* or *Iterative*.
- Data**Linear System Solver Disabled**: Disables the linear solver. Only use this for special cases.
It can be used to disable temporarily an equation since its solving is then not performed. There are, however cases where the solver is sent into an infinite loop instead.
- Data**Linear Tolerance**: The tolerance for the solver to stop. If the error is smaller than the tolerance, the solver run will be finished. Otherwise, the full number of Data**Linear Iterations** will be performed.
In the Elmer solver log you see how the error is minimized while the solver is running. (Look in the log at the end of every solver iteration for the value behind *Relative Change*). If it does not go down below a certain value but reaches a value above the current tolerance that is acceptable for you, you can increase the tolerance.

### Nonlinear System

This system is iterative and has the following properties:

- Data**Nonlinear Iterations**: Maximal number of iterations.
- Data**Nonlinear Newton After Iterations**: The nonlinear solver starts with the robust *Picard* algorithm. After some iterations, the algorithm is changed to the *Newton* algorithm which converges faster but is less robust if the results temporarily diverge (oscillations might occur). This setting sets the number of iterations after which the switch from the *Picard* to the *Newton* algorithm is made.
**Note**: the switch is made whatever is reached first, Data**Nonlinear Newton After Iterations** or Data**Nonlinear Newton After Tolerance**.
- Data**Nonlinear Newton After Tolerance**: The same as Data**Nonlinear Newton After Iterations** but here a tolerance is set. The tolerance is the norm of the nonlinear residual. If this is reached, the switch from the *Picard* to the *Newton* algorithm is made.
- Data**Nonlinear Tolerance**: The tolerance for the solver to stop. If the error is smaller than the tolerance, the solver run will be finished. Otherwise, the full number of Data**Nonlinear Iterations** will be performed.
In the Elmer output you see how the error is minimized while the solver is running. If it does not go down below a certain value that is acceptable but above the current tolerance, you can increase the tolerance.
- Data**Relaxation Factor**: This is THE most important setting in case the solver does not converge:

#### Relaxation Factor

If the solver iteration results oscillate numerically, the solver results cannot converge to a final, stable value. To avoid that, the calculated variable Ti of the i-th iteration/solver run is not taken as input for the next iteration, but Ti', a value that is "damped" with the result from the previous iteration. The relaxation factor λ is thereby defined as

Ti'=λTi+(1−λ)Ti−1

So for the default of 1.0, no damping is used. The smaller λ, the greater the damping and the longer the convergence time. Therefore if the solver does not converge, start changing the relaxation factor to 0.9, then to 0.8 and so on. Values below 0.3 are unusual and if you need this, you should have a closer look to the math of your analysis.
 For cases, where you get a proper convergence you can set λ above 1.0 to speed the convergence up.

### Steady State

This part of the settings has only one property:

- Data**Steady State Tolerance**: The specific steady state or coupled system convergence tolerance. All the equation solvers must meet their own tolerances for the variable ω2 they calculate before the whole system is deemed converged. The tolerance criterion is:

‖ui−ui−1‖<ϵ‖ui‖

whereas ϵ is the steady state tolerance and ui is the calculated variable in the i-th iteration/solver run.

FEM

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
