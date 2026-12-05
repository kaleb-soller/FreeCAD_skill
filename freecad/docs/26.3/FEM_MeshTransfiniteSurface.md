# FEM MeshTransfiniteSurface
<!-- source: https://wiki.freecad.org/FEM_MeshTransfiniteSurface | version: 26.3 | category: User_Documentation -->

Structured Transfinite Curve Structured Transfinite Volume FEM

| FEM MeshTransfiniteSurface |
| Menu location |
|---|
| Mesh → GMSH Refinements → Structured Transfinite Surface |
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

The **FEM MeshTransfiniteSurface** command creates a structured mesh on a face.

Task panel of the MeshTransfiniteSurface tool

## Usage

1. To enable the command a Mesh From Shape by Gmsh must be provided first.
2. Select the Mesh object in the Tree View.
3. There are several ways to invoke the command:

  - Press the Structured Transfinite Surface button.
  - Select the **Mesh → GMSH Refinements →  Structured Transfinite Surface** option from the menu.

4. Optionally, use the *Recombine* checkbox to enable recombination of triangular elements into quadrilateral ones.
5. If recombination is not enabled, select the triangle orientation: Left, Right, AlternateRight, AlternateLeft
6. Optionally, use the *Auto apply transfinite curves* checkbox and specify the number of nodes, distribution (Constant, Bump, Bump Inverted, Progression or Progression Inverted) and the corresponding coefficient.
7. Press the Add button. Select a face (and if needed also a vertex or multiple vertices). To remove objects from the selection, press the Remove button.
8. Click the OK button.
9. Close the task.
: Result: You now should see a new `TransfiniteSurface` object under the `FEMMeshGmsh` object in your active analysis container.
10. Double-click on the `FEMMeshGmsh` parent object in your Model Tree and press Run to force a mesh recalculation.
11. Close the task.

After the mesh has been created you can change its properties using the Property View. After you changed a property, you must reopen the Gmsh dialog again and click the Run button. (You can leave the dialog open while changing properties.)

You can create as many different transfinite surfaces as needed.

Illustration of the Left, Right, AlternateRight and AlternateLeft triangle orientations

## Notes

- Vertex selection can be optionally used to define the "tip" of a 3-sided surface. It is also needed for faces with more than 4 edges to select the 3 or 4 corner vertices.
- Using this tool with the *Auto apply transfinite curves* and *Recombine* checkboxes enabled is the easiest way to generate structured quadrilateral meshes using the transfinite Gmsh algorithm. All subfaces must have 3 or 4 edges, though.

Transfinite (structured) surface mesh

Structured Transfinite Curve Structured Transfinite Volume FEM FEM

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
