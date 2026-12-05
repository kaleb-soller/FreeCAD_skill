# FEM ResultShow
<!-- source: https://wiki.freecad.org/FEM_ResultShow | version: 26.3 | category: User_Documentation -->

Purge Results Apply Changes to Pipeline FEM

| FEM ResultShow |
| Menu location |
|---|
| Results → Show Result |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| RS |
| Introduced in version |
|---|
| - |
| See also |
|---|
| FEM Result pipeline, FEM tutorial |
|  |

## Description

The **ResultShow** command opens the dialog for a FEM results object. A Result object is automatically created when a FEM analysis was performed using either the solver Calculix or Z88.

A Result object holds the resulting mesh and can visualize the results. It is designed and therefore limited to thermomechanical results. Except for the Solver Elmer, it can be used as an alternative to a result pipeline. A result pipeline can be used to visualize any kind of results (also electrical etc.).

The units used for the Result object are those of the set unit system while for result pipelines, the units are SI.

The visualization of the results is only active when the dialog is open. However, the dialog settings are stored in the FreeCAD model file.

## Usage

1. Select the result object in the Tree View.
2. There are several ways to invoke the command:

  - Press the Show Result button.
  - Select the **Results →  Show Result** option from the menu.
  - Use the keyboard shortcut: R then S.

3. Alternatively you can also double-click on the Result object in the Tree View.

When the dialog is open, the result mesh will automatically be shown.

The dialog is shown at the left and offers the following features:

- Select a result type and the minimum and maximum will be displayed in the dialog. The result mesh will be colored accordingly.

- Click on the button **Histogram** to get a histogram what amount of result mesh nodes have a certain result. The histogram plot can be modified by the buttons in its toolbar. it is also possible to save the histogram as image using the save button from its toolbar.

- Check the option **Show** to enable the slider and to visualize the result mesh deformation. The slider value is a factor by which the result *Displacement Magnitude* is multiplied.
**Note**: The slider only affects the Displacement Magnitude, not its X, Y, Z components. You can set the **Factor** directly and change **Slider Max** to adjust the range of the slider.

- introduced in 1.1: Click the **Start Animation** button to animate the results with the currently set deformation scale factor x. Click **Stop Animation** or close the task panel to stop running the animation. You can set **Number of Steps per Cycle** (how many deformation states/steps up to the defined factor are shown in each loop), **Number of Cycles** (how many loops the animation does) and **Frame Rate** (how fast the animation goes - steps per second). introduced in 26.3: It's also possible to switch between **Full cycle** (from -x to +x) and **Half cycle** (from 0 to +x) animation.

- With the button **Calculate** you can perform calculations of the results. Input in the text box below the button an equation of your choice. Predefined is the equation *P1-P3*. This means the result *Min Principal Stress* is subtracted from the *Max Principal Stress*. The variables for the possible results are explained in the box **User defined equation**.
After you input an equation press the button and the result will be shown in the fields displaying the minimum and maximum. The result mesh will be colored accordingly.
**Note**: The calculation results always have the unit MPa, mm or T, no matter what unit system you use.

Purge Results Apply Changes to Pipeline FEM FEM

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
