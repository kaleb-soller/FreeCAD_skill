# FEM CreateElementsSet
<!-- source: https://wiki.freecad.org/FEM_CreateElementsSet | version: 26.3 | category: User_Documentation -->

Structured Transfinite Volume FEM Mesh to Mesh FEM

| FEM CreateElementsSet |
| Menu location |
|---|
| Mesh → Erase Elements |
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
| FEM tutorial |
|  |

## Description

The **FEM CreateElementsSet** command hides the elements selected by a polygon from the FEM mesh or results mesh, making it possible to remove the selected parts of the mesh from the view and see the elements inside the mesh.

Mesh inside a sphere (with interior refinement) revealed by hiding the elements on one half of the sphere.

## Usage

1. Select a FEM mesh (created by Netgen/Gmsh or imported) or the results mesh in the tree.
2. Select the **Mesh →  Erase Elements** option from the menu.
3. Optionally, enter the name of the tool's object that will be created in the tree.
4. Press the Poly button and click on a few arbitrary locations in the 3D View to define the selection polygon.
5. Right-click and select *Inner* or *Outer* (to choose whether the elements inside the selection polygon should be erased or the ones outside of it) or *Cancel* if you want to quit the polygonal selection tool.
6. The selected elements will be hidden from the mesh while the number of hidden and kept elements will be shown in the Report View.
7. Click the OK button. You will notice new objects in the tree - one named as specified (*ElementSet* by default) and one named *NewFemMesh* or *NewResultMesh* depending on the input. In the case of the results mesh, there will also be a copy of the original mesh named *StartResultMesh*. The *ElementSet* object can be used to access the tool again.
8. To remove the new objects from the tree and keep only the original mesh, double-click on the *ElementSet* object and press the Restore button. The original mesh won't be automatically brought back to visibility.

## Notes

- To hide more elements from the same FEM mesh after the initial use of the tool, you have to manually select the new (modified) mesh. This is not the case with the results meshes.

Structured Transfinite Volume FEM Mesh to Mesh FEM FEM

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
