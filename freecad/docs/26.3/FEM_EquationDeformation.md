# FEM EquationDeformation
<!-- source: https://wiki.freecad.org/FEM_EquationDeformation | version: 26.3 | category: User_Documentation -->

Elasticity Equation Electrostatic Equation FEM

| FEM EquationDeformation |
| Menu location |
|---|
| Solve → Mechanical Equations → Deformation Equation |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.21 |
| See also |
|---|
| Elasticity equation, FEM tutorial |
|  |

## Description

This equation describes the nonlinear elastic deformation of solid bodies.

For information about the math of the equation, see the Elmer models manual, section *Finite Elasticity*.

## Usage

1. Add an Elmer solver.
2. Select it in the Tree View.
3. There are several ways to invoke the command:

  - Press the Deformation Equation button.
  - Select the **Solve → Mechanical Equations →  Deformation Equation** option from the menu.

4. Change the equation's solver settings or the general solver settings if necessary.

## Solver Settings

For the general solver settings, see the Elmer solver settings.

The deformation equation provides these special settings:

- Data**Calculate Pangle**: If the principal angles should be calculated.
- Data**Calculate Principal**: If all stresses should be calculated.
- Data**Calculate Strains**: If strains will be calculated. This will also calculate the stresses, even if Data**Calculate Principal** or Data**Calculate Stresses** is *false*.
- Data**Calculate Stresses**: If stresses should be calculated. Compared to Data**Calculate Principal** the Tresca yield criterion and the principal stress will not be calculated.
- Data**Initialize State Variables**: See the Elmer manual for more info.
- Data**Mixed Formulation**: See the Elmer manual for more info.
- Data**Neo Hookean Model**: Uses the neo-Hookean material model.
- Data**Variable**: The variable for the deformation equation. Change there the *3* to *2* if you have a 2D geometry. For the special case that you have Data**Mixed Formulation** and Data**Neo Hookean Model** set to *true*, the variable number must be geometry dimensions + 1, so for 3D geometry the *3* must be changed to *4*.

Equation:

- Data**Plane Stress**: Computes solution according to the plane stress situation. Applies only for 2D geometry.

## Analysis Feature Information

The deformation equation takes the following analysis features into account if they are set:

- Fixed boundary condition
- Displacement boundary condition
- Force load
- Initial temperature condition
- Pressure load
- Gravity load
- Spring

### Note

- Except for calculations in 2D, for all the above analysis features it is important that they act on a face. Features in 3D set to lines or vertices are not recognized by the Elmer solver.

## Results

The available results depend on the solver settings. If none of the Data**Calculate *** settings was set to *true*, only the displacement is calculated. Otherwise also the corresponding results will be available.

Elasticity Equation Electrostatic Equation FEM FEM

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
