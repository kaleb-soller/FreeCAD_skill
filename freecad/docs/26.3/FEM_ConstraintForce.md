# FEM ConstraintForce
<!-- source: https://wiki.freecad.org/FEM_ConstraintForce | version: 26.3 | category: User_Documentation -->

Spring Boundary Condition Pressure Load FEM

| FEM ConstraintForce |
| Menu location |
|---|
| Model → Mechanical Boundary Conditions and Loads → Force Load |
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
| FEM ConstraintPressure |
|  |

| Solvers |
|---|
| All |

## Description

Applies a force of a given value [N] to the selected geometry.

## Usage

1. There are several ways to invoke the command:

  - Press the Force Load button.
  - Select the **Model → Mechanical Boundary Conditions and Loads →  Force Load** option from the menu.

2. The Mesh object will be hidden automatically and reveal the original model. If the Mesh object is still visible, do one of the following to hide it:

  - Select the Mesh object in the Tree View and press spacebar.
  - Right-click on the Mesh object in the Tree View and select **Hide selection** from its context menu.

3. The **Analysis feature parameters** dialog in the task panel has also been opened.
4. Press the Add button and select one or more of either *faces*, *edges* or *vertices* in the 3D View to apply the force to. The selected items will appear in the list of geometrical objects.
5. Optionally press the Remove button and deselect one or more of the selected items in the 3D View. The deselected items will be removed from the list of geometrical objects.
6. Specify the **Force** value in [N].
7. Optionally select a face or an edge and press the Direction button to change the force direction. In a typical case, you'll leave this field empty to apply the force in the normal direction.
8. Optionally check the **Reverse direction** checkbox to reverse the force direction.
9. Click OK to finish.

## Properties

- Data**Enable Amplitude** - introduced in 1.1: Enables the use of CalculiX's amplitude for the time variation of the force load. At a given time, magnitude of the load is multiplied by the amplitude value corresponding to that time. Linear interpolation is used between the specified values. Constant values are used outside of the specified range.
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

- The defined force is applied uniformly to the selected objects. For example, if you define one force load with 200 N applied to two faces having the same area, each face will be uniformly loaded with 100 N.
- This feature uses the *CLOAD card in CalculiX.

Spring Boundary Condition Pressure Load FEM FEM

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
