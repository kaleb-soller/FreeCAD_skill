# FEM PostHistogram
<!-- source: https://wiki.freecad.org/FEM_PostHistogram | version: 26.3 | category: User_Documentation -->

Create Lineplot Create Table FEM

| FEM PostHistogram |
| Menu location |
|---|
| Results → Data Visualizations → Create Histogram |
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
| FEM tutorial |
|  |

## Description

The **FEM PostHistogram** function creates a histogram based on data from a selected pipeline or filter.

Example of a histogram

## Usage

1. There are several ways to invoke the command:

  - Press the Create Histogram button.
  - Select the **Results → Data Visualizations →  Create Histogram** option from the menu.

2. The task panel is opened.
3. Press the Add data from button, select a pipeline or filter as a data source and one of two types of histograms from the drop-down list:

  -  add FieldData - uses selected output variable and results from all nodes, the X-axis shows the output variable values while the Y-axis shows the number of nodes so the plot visualizes how many nodes have a given value of output variable; if the *One field for each frame* checkbox is enabled, there are separate bars for each frame
  -  add IndexOverFrames - uses selected output variable and results from a node with a specified index (number), the X-axis shows the output variable values while the Y-axis shows number of frames so the plot visualizes how many frames have a given value of output variable at the selected node

4. Configure the histogram:

  - Press the middle button by default showing Index to set the output data source and index.
  - Press the 3rd button from the left by default showing blue rectangle to set the histogram bar and line appearance.
  - Press the rightmost button with X symbol to delete the Histogram object.
  - Press the OK button to finish.

5. Set **Histogram view settings** - number of Bins, Type, Cumulative (shows how many values fall up to and including each bin - cumulative sum from left to right) or not, Legend and its location and type the labels (Title, X Axis, Y Axis) as well as change the Bar width and Hatch Line Width.
6. Press the Show plot button to display the histogram plot.
7. Press the Show data button to display a table with data used for the histogram.
8. Press the OK button to finish and close the task panel.

Create Lineplot Create Table FEM FEM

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
