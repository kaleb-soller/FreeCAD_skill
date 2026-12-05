# FEM ConstraintSelfWeight
<!-- source: https://wiki.freecad.org/FEM_ConstraintSelfWeight | version: 26.3 | category: User_Documentation -->

Centrifugal Load Initial Temperature FEM

| FEM ConstraintSelfWeight |
| Menu location |
|---|
| Model → Mechanical Boundary Conditions and Loads → Gravity Load |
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

Defines a gravity acceleration acting on the whole model in the prescribed direction.

0.21 and below: The acceleration has a fixed value of 9.81 m/s^2.

Cantilever with tip mass subjected to gravity load

## Usage

1. There are several ways to invoke the command:

  - Press the Gravity Load button.
  - Select the **Model → Mechanical Boundary Conditions and Loads →  Gravity Load** option from the menu.

2. A **ConstraintSelfWeight** object is created.
3. introduced in 1.0: Optionally change its Data**Gravity Acceleration** property.
4. Optionally change its Data**Gravity Direction** property.

## Scripting

New object:

```
import ObjectsFem
ObjectsFem.makeConstraintSelfWeight(name)

```

Add object to the analysis named Analysis:

```
App.ActiveDocument.Analysis.Member = App.ActiveDocument.Analysis.Member + [(object)]

```

Example:

```
import ObjectsFem
selfweight_obj = ObjectsFem.makeConstraintSelfWeight("MySelfWeightObject")
App.ActiveDocument.Analysis.Member = App.ActiveDocument.Analysis.Member + [selfweight_obj]

```

## Solver CalculiX

### Limitations

- 0.21 and below: You need to modify the .inp file to edit gravity acceleration.
- Self-weight is applied to the element set Eall which includes the whole model.

### Editing CalculiX input file

The acceleration constant can be manually edited after generating the CalculiX input file.

Example of lines in the .inp file:

```
*DLOAD
Eall,GRAV,9810,0.0,0.0,-1.0

```

where 9810 is a gravity acceleration magnitude in [mm/s^2], and 0,0,-1 is the direction vector. The value can be set as a multiple of standard gravity acceleration to simulate loading of e.g. 4g.

## Solver Z88

- Currently, not implemented in the Z88 solver.

Centrifugal Load Initial Temperature FEM FEM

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
