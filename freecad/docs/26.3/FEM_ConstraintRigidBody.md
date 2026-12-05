# FEM ConstraintRigidBody
<!-- source: https://wiki.freecad.org/FEM_ConstraintRigidBody | version: 26.3 | category: User_Documentation -->

Fixed Boundary Condition Displacement Boundary Condition FEM

| FEM ConstraintRigidBody |
| Menu location |
|---|
| Model → Mechanical Boundary Conditions and Loads → Rigid Body Constraint |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| FEM Constraint displacement |
|  |

| Solvers |
|---|
| CalculiX |

## Description

Defines the CalculiX's rigid body constraint that constrains the motion of the nodes of a selected geometrical entity to the motion of a reference node whose location is defined by the user. In practice, this can be used to apply a boundary condition or load that will be propagated to the selected object. Since the reference node has rotational degrees of freedom, it's possible to apply a moment load or a rotational boundary condition to any face this way. The location of the reference node can be selected, if it's offset from a geometrical entity, a remote load (a force acting on a lever) can be applied.

## Usage

1. There are several ways to invoke the command:

  - Press the Rigid Body Constraint button.
  - Select the **Model → Mechanical Boundary Conditions and Loads →  Rigid Body Constraint** option from the menu.

2. Press the Add button.
3. In the 3D View select the geometrical element(s) (vertices, edges or faces but not a mix of them) to which the constraint should be applied. To remove objects from the selection, press the Remove button and click on them.
4. Specify the coordinates of the reference node. A spherical symbol will show this location.
5. Choose modes for the 3 translational and 3 rotational degrees of freedom (DOFs):

  - *Free* - default, no boundary condition or load on that DOF
  - *Constraint* - displacement/rotation boundary condition with a specified value (default: 0 = fixed) on that DOF - for rotation, one needs to set an axis (X, Y or Z) and specify the *Angle*
  - *Load* - force/moment load with a specified value on that DOF

Cantilever beam subjected to torsion. Green pins show the face to which rigid body constraint is applied, large green sphere is a reference node. Moment is defined in the proper axis.

Cantilever beam subjected to combined loading (bending and torsion) via so-called remote force. Reference node is offset from a beam and a force pointing downwards is applied to it.

## Properties

- Data**Enable Amplitude** - introduced in 1.1: Enables the use of CalculiX's amplitude for the time variation of the rigid body constraint boundary condition or load. At a given time, magnitude of the boundary condition or load is multiplied by the amplitude value corresponding to that time. Linear interpolation is used between the specified values. Constant values are used outside of the specified range.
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

## Limitations

- 1.0 and below: Currently, the moment units can be somewhat confusing. To apply 1 N*m, one needs to set 1 J in the input field (those units are equivalent).
- The feature can be applied only to vertices, edges and faces for now, support for solids (to make whole volumes/parts rigid) should follow in the future.
- The selected object is made rigid. To apply loads in a more flexible way, one would need to use CalculiX's distributing coupling constraints which are currently unsupported.

## Notes

- This constraint is the standard way of applying torque to arbitrary parts. The other options are the Local coordinate system (only for cylindrical faces) or a pair of forces but the rigid body constraint should be sufficient in pretty much all the cases.
- No other constraints/boundary conditions should be applied to the nodes involved in a rigid body constraint.
- When applying this constraint to a vertex or an edge, one should set a proper rotational DOF (in the case of an edge, the one that will prevent the rotation about it) to zero.
- This feature uses the *RIGID BODY card in CalculiX.

Fixed Boundary Condition Displacement Boundary Condition FEM FEM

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
