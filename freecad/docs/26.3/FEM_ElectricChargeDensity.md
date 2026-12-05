# FEM ElectricChargeDensity
<!-- source: https://wiki.freecad.org/FEM_ElectricChargeDensity | version: 26.3 | category: User_Documentation -->

Magnetization Boundary Condition Initial Flow Velocity Condition FEM

| FEM ConstraintElectricChargeDensity |
| Menu location |
|---|
| Model → Electromagnetic Boundary Conditions → Electric Charge Density |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.1 |
| See also |
|---|
| FEM capacitance example, FEM tutorial |
|  |

| Solvers |
|---|
| 1.0 and below: Elmer 1.1 and above: Elmer, CalculiX |

## Description

Creates electric charge density load. To be used together with the Electrostatic equation.

introduced in 1.1: Works also with the refactored CalculiX solver object.

Electric charge density boundary condition in the capacitance of concentric cylinders example

## Usage

1. There are several ways to invoke the command:

  - Press the Electric Charge Density button.
  - Select the **Model → Electromagnetic Boundary Conditions →  Electric Charge Density** option from the menu.

2. Select a mode:

  - *Interface* - free surface charge density (to be applied to surfaces in 3D analyses and edges in 2D analyses) allowing modeling of charged layers, equivalent to Electric Flux Density in Electrostatic potential boundary condition, specify *Density*
  - *Source* - free volume charge density (to be applied to solids in 3D analyses and surfaces in 2D analyses), specify *Density*
  - *Total Interface* - total charge distributed across the free surface, specify *Total Charge*
  - *Total Source* - total charge distributed across the free volume, specify *Total Charge*.

    - introduced in 26.3: The *Concentrated* checkbox makes it possible to switch from distributed to concentrated load and apply it to edges and vertices if CalculiX is used as the solver.

3. Press the Add button.
4. In the 3D View select the object the load should be applied to. introduced in 1.1: To remove objects from the selection, press the Remove button.

## Options

The dialog offers the following settings:

- **Interface Charge Density**: To specify interface charge density in C/m^2.
- **Mode**: To choose between the Interface, Source, Total Interface and Total Source modes.
- **Source Charge Density**: To specify source charge density in C/m^3.
- **Total Charge**: To specify total charge in C.

Magnetization Boundary Condition Initial Flow Velocity Condition FEM FEM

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
