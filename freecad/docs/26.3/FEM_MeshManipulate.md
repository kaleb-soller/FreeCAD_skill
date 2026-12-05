# FEM MeshManipulate
<!-- source: https://wiki.freecad.org/FEM_MeshManipulate | version: 26.3 | category: User_Documentation -->

Shape-Based Refinement Advanced Refinement Types FEM

| FEM MeshManipulate |
| Menu location |
|---|
| Mesh → GMSH Refinements → Manipulate Refinement |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| FEM tutorial |
|  |

| Solvers |
|---|
| All |

## Description

The **FEM MeshManipulate** command allows to manipulate the output of a refinement in various ways.

Task panel of the MeshManipulate tool

## Usage

1. To enable the command a Mesh From Shape by Gmsh must be provided first.
2. Select the Mesh object in the Tree View.
3. There are several ways to invoke the command:

  - Press the Manipulate Refinement button.
  - Select the **Mesh → GMSH Refinements →  Manipulate Refinement** option from the menu.

4. Select the manipulation type:

  - *Restrict* - restricts the application of the child refinement to the selected reference elements

    - Use the *Include boundary* checkbox to include the boundary of the selected reference elements

  - *Threshold* - applies a threshold to the child refinements' value:

    - Use the input value vs output size fields to control the thresholds
    - Optionally, use the *Linear interpolation* checkbox to define if interpolation of the mesh size between SizeMinimum and SizeMaximum should be linear or sigmoid function
    - Optionally, use the *Stop at max input* checkbox - keep it enabled to not impose mesh size outside *Distance Maximum*

  - *Mean* - calculates the mean value of child refinement G

    - Specify *Delta*

  - *Gradient* - computes the finite difference gradient of child refinement G

    - Select *Kind*: X, Y, Z or Mean
    - Specify *Delta*

  - *Curvature* - computes the curvature of child refinement G

    - Specify *Delta*

  - *Laplacian* - computes finite difference of the Laplacian of child refinement G

    - Specify *Delta*

5. Optionally, press the  button to edit the global refinement preview settings:

  - *Auto enable on open* - automatically enables the visualization of the refinement mesh size when opening a refinement task dialog.
  - *Preview mesh fineness* - determines how fine the preview mesh is. Larger number means finer mesh (smaller elements).

6. Optionally, press the Visualize button to visualize the refinement mesh size output. It shows the mesh sizes given by the refinement as colors on a preview mesh. Note that the preview evaluates the refinement on a coarse mesh so details smaller than the mesh size may not be visible.
7. Press the Add button. Select a vertex, edge, face or solid as reference geometries for restriction. To remove objects from the selection, press the Remove button.
8. Click the OK button.
9. Close the task.
: Result: You now should see a new `Manipulate` object under the `FEMMeshGmsh` object in your active analysis container.
10. Drag the refinement that should be altered into the `Manipulate` object in the document tree. The refinement will be grouped under the `Manipulate` object.
11. Double-click on the `FEMMeshGmsh` parent object in your Model Tree and press Run to force a mesh recalculation.
12. Close the task.

After the mesh has been created you can change its properties using the Property View. After you changed a property, you must reopen the Gmsh dialog again and click the Run button. (You can leave the dialog open while changing properties.)

You can create as many different refinement manipulations as needed.

Distance based refinement restricted to the top surface and its boundary (highlighted)

Shape-Based Refinement Advanced Refinement Types FEM FEM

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
