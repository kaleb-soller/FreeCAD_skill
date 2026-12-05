# FEM MaterialReinforced
<!-- source: https://wiki.freecad.org/FEM_MaterialReinforced | version: 26.3 | category: User_Documentation -->

Non-Linear Mechanical Material Material Editor FEM

| FEM MaterialReinforced |
| Menu location |
|---|
| Model → Materials → Reinforced Material (Concrete) |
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
| FEM tutorial |
|  |

| Solvers |
|---|
| CalculiX |

## Description

Creates a reinforced matrix material. It combines a matrix material (e.g. concrete) and a reinforcement material (e.g. steel).

The FEM reinforced material task panel

## Usage

1. There are several ways to invoke the command:

  - Press the Reinforced Material (Concrete) button.
  - Select the **Model → Materials →  Reinforced Material (Concrete)‏‎** option from the menu.

2. Select the *Matrix Material* from the drop-down list.
3. Optionally press the Launch Editor button to access the Material Editor. The following material properties have to be defined: Young's modulus, Poisson's ratio, compressive strength and angle of friction.
4. Select the *Reinforcement Material* from the drop-down list.
5. Optionally press the Launch Editor button to access the Material Editor. A yield strength has to be defined.

## Notes

- To edit an existing MaterialReinforced object: Double-click it in the Tree View.
- In the CalculiX solver settings, one has to set Material Nonlinearity to linear if FEM MaterialMechanicalNonlinear is not used.
- More information about this feature, and an example of its usage, can be found in Analysis of reinforced concrete with FEM.
- For a video tutorial (based on the FEM Tutorial) that uses this tool, watch: FEM MaterialReinforced tutorial.

Non-Linear Mechanical Material Material Editor FEM FEM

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
