# FEM MeshShape
<!-- source: https://wiki.freecad.org/FEM_MeshShape | version: 26.3 | category: User_Documentation -->

2D Boundary Layer Manipulate Refinement FEM

| FEM MeshShape |
| Menu location |
|---|
| Mesh → GMSH Refinements → Shape-Based Refinement |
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

The **FEM MeshShape** command can be used to set mesh size within and outside of a geometric shape (box, sphere or cylinder).

Task panel of the MeshShape tool

## Usage

1. To enable the command a Mesh From Shape by Gmsh must be provided first.
2. Select the Mesh object in the Tree View.
3. There are several ways to invoke the command:

  - Press the Shape-Based Refinement button.
  - Select the **Mesh → GMSH Refinements →  Shape-Based Refinement** option from the menu.

4. Edit the size inside and outside of the shape as well as the thickness of the transition layer between the in/out mesh sizes (added outside of the shape).
5. Select the shape from the drop-down list and adjust its location and size using the input fields or 3D View draggers:

  - *Box* - set the center coordinates, length, width and height
  - *Sphere* - set the center coordinates and radius
  - *Cylinder* - set the center coordinates, axis and radius

6. Click the OK button.
7. Close the task.
: Result: You now should see a new `Shape` object under the `FEMMeshGmsh` object in your active analysis container.
8. Double-click on the `FEMMeshGmsh` parent object in your Model Tree and press Run to force a mesh recalculation.
9. Close the task.

After the mesh has been created you can change its properties using the Property View. After you changed a property, you must reopen the Gmsh dialog again and click the Run button. (You can leave the dialog open while changing properties.)

You can create as many different shape-based refinements as needed.

Example of a shape-based mesh refinement using a sphere

2D Boundary Layer Manipulate Refinement FEM FEM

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
