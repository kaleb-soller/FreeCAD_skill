# FEM ConstraintInitialTemperature
<!-- source: https://wiki.freecad.org/FEM_ConstraintInitialTemperature | version: 26.3 | category: User_Documentation -->

Gravity Load Heat Flux Load FEM

| FEM ConstraintInitialTemperature |
| Menu location |
|---|
| Model → Thermal Boundary Conditions and Loads → Initial Temperature |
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
| CalculiX, Elmer |

## Description

Defines an initial temperature for a thermo-mechanical analysis.

introduced in 1.1: May also be used to prescribe a temperature field in a static analysis step (to simulate thermal expansion with no need for thermomechanical analysis with temperature boundary condition).

Two cubes with different initial temperatures exchanging heat

## Usage

1. There are several ways to invoke the command:

  - Press the Initial Temperature button.
  - Select the **Model → Thermal Boundary Conditions and Loads →  Initial Temperature** option from the menu.

2. Enter an initial temperature value for the analysis.

## Limitations

1.0 and below: This tool applies the initial temperature to all nodes in the FEA model - it's not possible to select individual regions.

## Properties

- Data**Initial Temperature**: Initial temperature magnitude.
- Data**References** - introduced in 1.1: Regions to which the initial temperature is applied.
- Data**Enable Final Temperature** - introduced in 1.1: Enabled prescribed temperature field in a static analysis step.
- Data**Final Temperature** - introduced in 1.1: Value of a prescribed temperature field in a static analysis step.
- Data**Enable Amplitude** - introduced in 1.1: Enables the use of CalculiX's amplitude for time variation of the prescribed temperature field. At a given time, magnitude of the field is multiplied by the amplitude value corresponding to that time. Linear interpolation is used between the specified values. Constant values are used outside of the specified range.
- Data**Amplitude Values** - introduced in 1.1: Amplitude table in the following format:

:

```
time_1, amplitude_value_1
…

```

## Notes

- This tool uses the *INITIAL CONDITIONS card in CalculiX.
- introduced in 1.1: The final temperature option uses the *TEMPERATURE card in CalculiX.
- Initial temperature has to be defined for all thermomechanical analyses performed with CalculiX, even the steady-state ones.

Gravity Load Heat Flux Load FEM FEM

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
