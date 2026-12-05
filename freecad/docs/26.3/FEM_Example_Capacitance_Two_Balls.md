# FEM Example Capacitance Two Balls
<!-- source: https://wiki.freecad.org/FEM_Example_Capacitance_Two_Balls | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Finite Element Analysis |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 30 min |
| Authors |
|---|
| Sudhanshu Dubey |
| FreeCAD version |
|---|
| 0.19 or above |
| Example files |
|---|
| Created programmatically |
| See also |
|---|
| *None* |
|  |

## Introduction

This example is meant to show how to simulate the 6th example of Elmer GUI Tutorials, **Electrostatic equation – Capacitance of two balls**, using the new FEM Examples. It illustrates how to setup the example, study it's various parts, solve it using the Elmer Solver and visualize the results using Clip Filter.

The final result of this tutorial

## Requirements

- A compatible version of FreeCAD designated in the tutorial overview.
: Use the **Help → About FreeCAD** to see the version of FreeCAD installed
- No external software is needed for loading the example, viewing the mesh and geometry as well as for visualizing the results.
- For solving the finite element analysis (FEA), the solver software Elmer must be installed on your computer. See this page for how to install Elmer.

## Set up the example

### Load FEM Workbench

- Start FreeCAD, the Start Workbench should be loaded
- Switch to FEM workbench.

### Load the example

- Go to **Utilities →  Open FEM examples**.
- When the GUI opens, find and open "Electrostatics Capacitance Two Balls". You can easily find the example in **All** or in **Solvers → Elmer**. For opening the example, either double click on it or select it and click Setup.

## Understanding the Simulation Case

This case presents the solution of the capacitance of perfectly conducting balls in free space. A voltage difference between the balls results to electric charge being introduced to the system. The balls have also self-capacitance that comes from the voltage difference with the far field. Therefore a symmetric capacitance matrix with of size 2 × 2 needs to be solved. The capacitances may be computed from two different voltage configurations.

## Understanding the Model

- The model contains three spheres.

1. The two smaller ones are the perfectly conducting balls.
2. The bigger one is to simulate the surrounding air.

- The two smaller spheres are fused together and then that fusion is is cut from the bigger sphere.

The initial model

## Analysis container and its objects

The objects used in this electrostatic analysis:

1.  Analysis container
2.  SolverElmer
3.  Electrostatic, the electrostatics equation
4.  FemMaterial, a fluid material to represent the surrounding air
5.  ElectrostaticPotential, constraints (3 of them)
6.  ConstantVaccumPermittivity, optional
7.  Mesh, a Gmsh mesh
8.  MeshRegion, a mesh region for the smaller spheres

The objects as they appear in the Tree View

## Running the FEA

- In Tree View double click on the solver object .
- Click on Write in the same task panel. Watch the log window until it prints "write completed". You can ignore the warning about the vacuum permittivity that might appear.
- Click on Run. Since this is a small analysis it should take a few seconds to run so wait till you see "ELMER SOLVER FINISHED AT" in the output.
- Click on Close in the task panel after the run is finished.
- Two new result objects should be created in the Tree View,  SolverElmerResult and  SolverElmerOutput.

If you get an error message on solver binary or similar when triggering the analysis, check the installation of Elmer.

## Visualizing Results

- Make sure the mesh is invisible. If not, select the  Mesh object and press Space to toggle the visibility.
- Also make sure the Cut object is invisible.
- Double click on the  SolverElmerResult object to open its task dialog.
- Change the "Field" to "potential" and press OK.
- You will notice that the color of the sphere has changed to blue and that the gradient on the right is showing values from 0 to 1. It should look something like this:

## Post Processing the Result

- While we have successfully visualised the potential result, currently we are only seeing the zero potential in the air surrounding the two balls. To view the potential on the balls we need to apply a clip filter.
- In the Tree View select the  SolverElmerResult object and then from the tool bar click on the button  Region Clip Filter.
- This will open a dialog with the filter configurations. Click there on the button  Create and choose  Plane. This adds a plane through the center of the sphere at which the result mesh is cut. To smooth the cut face, check the option **Cut Cells**. Eventually click Apply.

- In the Tree View there is a new entry called Functions. It contains the created  Plane. Make it invisible using Space.
- Double-click on the  Clip object in the Tree View.
- Change the "Field" to "potential" and press OK.
- Toggle the visibility of the  SolverElmerResult object using Space and you should see something like this:

Now we can clearly see that potential distribution in and around the balls.

Note that when Apply Changes is on, you would have been able to select the "Field" in the clip dialog directly and not to reopen it after the plane was created.

## Finding the Capacitance

- Our actual focus is to find the capacitance which is contained in the  SolverElmerOutput.
- Double click on  SolverElmerOutput to open it. Scroll down till you find:

```
StatElecSolve: Capacitance matrix computation performed (i,j,C_ij)
StatElecSolve:   1  1    5.07016E+00
StatElecSolve:   1  2    1.69328E+00
StatElecSolve:   2  2    5.07201E+00

```

- Here, our desired result is `C12 = 1.69328`. This value is close to the `1.691` given in the Elmer GUI Tutorials. We can get an even closer value by making a finer Mesh Region but this activity is left for the user. Also, the user is advised to play with the Clip Filter to get a visual result similar to the first picture of this tutorial.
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
