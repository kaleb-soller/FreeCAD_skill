# FEM ConstraintPressure
<!-- source: https://wiki.freecad.org/FEM_ConstraintPressure | version: 26.3 | category: User_Documentation -->

Force Load Centrifugal Load FEM

| FEM ConstraintPressure |
| Menu location |
|---|
| Model → Mechanical Boundary Conditions and Loads → Pressure Load |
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
| FEM Constraint force |
|  |

| Solvers |
|---|
| CalculiX, Elmer, Z88 |

## Description

Applies a pressure load to a face (introduced in 1.1: or edge in 2D models).

## Usage

1. There are several ways to invoke the command:

  - Press the Pressure Load button.
  - Select the **Model → Mechanical Boundary Conditions and Loads →  Pressure Load** option from the menu.

2. Press the Add button and select face(s) (introduced in 1.1: or edge(s) in 2D models) in the 3D View. Optionally press the Remove and click on the faces/edges that you want to remove from the selection.
3. Edit the appropriate window to specify the pressure load in MPa.
4. Tick the box to reverse the direction if necessary.

Pressure load applied to a cylinder

## Properties

- Data**Enable Amplitude** - introduced in 1.1: Enables the use of CalculiX's amplitude for the time variation of the pressure load. At a given time, magnitude of the load is multiplied by the amplitude value corresponding to that time. Linear interpolation is used between the specified values. Constant values are used outside of the specified range.
- Data**Amplitude Values** - introduced in 1.1: Amplitude table in the following format:

:

```
time_1, amplitude_value_1
…

```

: Default is linear increase from 0% at t=0 to 100% at t=1:
:

```
0, 0
1, 1

```

## Notes

- Distribution of the pressure on a face is always uniform and always perpendicular to the face.

- 0.21 and below: Pressure load can be applied to shells but only when Gmsh is used for meshing and group meshing is set to true. It is hardcoded as true so the user doesn't have to worry about that. However, due to a bug, pressure load may require remeshing to work on shells.
- This feature uses the *DLOAD card in CalculiX.

Force Load Centrifugal Load FEM FEM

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
