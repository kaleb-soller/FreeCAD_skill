# FEM tutorial
<!-- source: https://wiki.freecad.org/FEM_tutorial | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Finite Element Analysis |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 10 minutes + Solver time |
| Authors |
|---|
| Drei |
| FreeCAD version |
|---|
| 0.17 or above |
| Example files |
|---|
| *None* |
| See also |
|---|
| *None* |
|  |

## Introduction

This tutorial is meant to introduce the reader to the basic workflow of the FEM Workbench, as well as most of the tools that are available to perform a static analysis.

## Requirements

- FreeCAD version 0.17 or above.
- Netgen and/or GMSH is installed on the system (included in the FreeCAD installation).
- Calculix is installed on the system (included in the FreeCAD installation).
- The reader has the basic knowledge to use the Part and PartDesign Workbenches.

## Procedure

### Modeling

In this example a Cube is used as the study object, but any model created in the Part or PartDesign Workbenches can be used instead.

1. Press the Std New button to create a new document.
2. Activate the Part Workbench.
3. Create a Cube.
4. Change its **Dimensions** to the following:

  1. Length: 8.000 m.
  2. Width: 1.000 m.
  3. Height: 1.000 m.

Now we have a model to work with.

### Creating the Analysis

1. Activate the FEM Workbench.
2. Select the **Model →  Analysis container‏‎** option from the menu.

### Constraints and Forces

1. Hide the mesh from the Tree View.
2. Show the original model.
3. Select Create FEM fixed constraint.
4. Click Add, select the back face of the Cube object (face on the **YZ** axis) and click OK.
5. Select Create FEM force constraint.
6. Click Add, select the front face of the Cube object (the face parallel to the back face) and set the **Force [N]** value to 9000000.
7. Set the **Direction** to **-Z** by selecting one of the face edges parallel to that direction.
8. Click OK.

We now have established the restrictions and forces for our static study.

### Material

1. Select Material for solid and choose Calculix-Steel as the material.
2. Click OK.

### Meshing

It is recommended to make a mesh as the last step in the analysis preparations due to association to a geometry in FreeCAD. Depending on FreeCAD installation, there can be Netgen or GMSH meshers, you can use any of them.

#### Netgen

1. Select the model.
2. FEM mesh from shape by Netgen: Generates a finite element mesh for a model using Netgen.
3. In the meshing dialog, click Apply and OK.

You can also drag and drop a mesh to a Mechanical Analysis that does not have a mesh within the Tree View.

#### GMSH

1. Select the model
2. FEM mesh from shape by Gmsh: Generates a finite element mesh for a model using Gmsh.
3. In the meshing dialog, click Apply and OK.

We have now meshed our object and are ready to add constraints and forces.

### Running the Solver

#### Standard Procedure

1. Select the solver object  contained in the **Analysis** container.
2. Select Solver job control from the menu.
3. Select **Write .inp File**.
4. Select **Run CalculiX**.
5. Click OK.

#### Quick Procedure

1. Select the solver object  contained in the **Analysis** container.
2. Click on Run solver calculations.

### Analyzing Results

1. From the **Object Tree**, select the **CCX_Results** object.
2. Select Show result.
3. Choose among the different Result types to view the results.
4. The slider at the bottom can be used to alter the mesh visualization. This allows us to visualize the deformation experienced by the object, keep in mind that this is an approximation.
5. To remove the results select Purge results.
**Comparison to previous example file**

If you select the **Z displacement** result type, you can see that the obtained value is almost identical to the test example provided by FreeCAD. Differences may occur due to the quality of the mesh and the number of nodes it possesses.

 We are now finished with the basic workflow for the FEM Workbench.

## Notes

- For a video tutorial based on this written tutorial watch: FEM MaterialReinforced tutorial.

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
