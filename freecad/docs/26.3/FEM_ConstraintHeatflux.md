# FEM ConstraintHeatflux
<!-- source: https://wiki.freecad.org/FEM_ConstraintHeatflux | version: 26.3 | category: User_Documentation -->

Initial Temperature Temperature Boundary Condition FEM

| FEM ConstraintHeatflux |
| Menu location |
|---|
| Model → Thermal Boundary Conditions and Loads → Heat Flux Load |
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

Defines a heat flux load on a surface. The following heat flux types are supported:

- regular surface heat flux load q
- convective heat flux load on a surface at a temperature T with a film coefficient h and with the environment (sink/ambient) temperature T0. The convective heat flux q will satisfy: q=h(T−T0).
- introduced in 1.0: radiation heat flux on a surface. It satisfies: q=ϵσ(T4−T04) where ϵ is the surface emissivity and σ is the Stefan-Boltzmann constant.

Heat sink with convective heat flux load on the surfaces exposed to air

## Usage

1. There are several ways to invoke the command:

  - Press the Heat Flux Load button.
  - Select the **Model → Thermal Boundary Conditions and Loads →  Heat Flux Load** option from the menu.

2. Click the Add button. In the 3D View select the face(s) (introduced in 1.1: or edge(s) in 2D models) on which the heat flux load should be applied. Optionally, click the Remove button to remove the selected faces/edges from the selection list.
3. Choose the heat flux type and specify its parameters:

  - *Flux* - general heat flux, enter the *Surface Heat Flux* in Watts per surface area (W/m^2)
  - *Convection* (default) - convective heat flux, enter the desired *Film Coefficient* and *Ambient Temperature*
  - introduced in 1.0: *Radiation* - radiation heat flux, enter the surface *Emissivity* and *Ambient Temperature*

## Properties

- Data**Ambient Temp**: Ambient temperature (for *Convection* and *Radiation* modes).
- Data**Film Coef**: Film coefficient (for *Convection* mode).
- Data**Emissivity**: Emissivity (for *Radiation* mode).
- Data**DFlux**: Distributed heat flux (for *DFlux* mode).
- Data**Constraint Type**: Type of heat flux load: *DFlux*, *Convection* or *Radiation*.
- Data**Cavity Radiation** - introduced in 1.1: Enable cavity (surface-to-surface) radiation (for *Radiation* mode).
- Data**Cavity Name** - introduced in 1.1: Name of the cavity definition to which the heat flux constraint belongs (for *Radiation* mode).
- Data**Closed Cavity** - introduced in 26.3: Specifies that the cavity is closed. For CalculiX, it sets a negative ambient temperature (for *Radiation* mode).
- Data**Enable Amplitude** - introduced in 1.1: Enables the use of CalculiX's amplitude for time variation of the heat flux load. At a given time, magnitude of the load is multiplied by the amplitude value corresponding to that time. Linear interpolation is used between the specified values. Constant values are used outside of the specified range.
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

- The heat flux load uses the following CalculiX cards depending on the selected mode:

  - *FILM for *Convection*
  - introduced in 1.0: *RADIATE for *Radiation*
  - *DFLUX for *Flux*

- 26.3 and above: Radiation heat flux including cavity radiation is also supported by Elmer.
Initial Temperature Temperature Boundary Condition FEM FEM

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
