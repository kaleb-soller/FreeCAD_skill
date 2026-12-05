# FEM ConstraintTie
<!-- source: https://wiki.freecad.org/FEM_ConstraintTie | version: 26.3 | category: User_Documentation -->

Contact Constraint Spring Boundary Condition FEM

| FEM ConstraintTie |
| Menu location |
|---|
| Model → Mechanical Boundary Conditions and Loads → Tie Constraint |
| Workbenches |
|---|
| FEM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| FEM Constraint pressure |
|  |

| Solvers |
|---|
| CalculiX |

## Description

Defines a tie constraint that connects the two selected surfaces in such a way that (as opposed to how contact works) they can't separate or slide on each other throughout the analysis. Thus, the surfaces remain permanently bonded all the time.

introduced in 1.0: Can be also used to define cyclic symmetry.

The FEM tie constraint task panel

## Usage

1. There are several ways to invoke the command:

  - Press the Tie Constraint button.
  - Select the **Model → Mechanical Boundary Conditions and Loads →  Tie Constraint** option from the menu.

2. 1.1 and below: Press the Add button in the task panel and then click on the face you want to add to tie constraint definition. Exactly two faces have to be added, one after the other. The first selected face will be the slave face while the second one will be the master face. introduced in 1.1: To remove faces from the selection, press the Remove button. introduced in 1.1: Edges may also be selected in 2D models.
26.3 and above: Press the Add button in the first geometry selector and pick a face or edge to add it as master geometry. If needed, press the Remove button to remove it. Repeat the same process for the second selector to define slave geometry.
3. Optionally define *Tolerance* - tie constraint will be applied only to slave surface nodes separated from the master surface by a distance not larger than the one specified here.
4. introduced in 1.0: Optionally check the *Enable Adjust* box to allow the slave surface nodes to be automatically moved to lie on the master surface if they are involved in the constraint (i.e. meet the tolerance criterion). This option should be used carefully, as it often leads to negative jacobian errors if the gap between the surfaces is too large, the meshes are too mismatched and the tolerance is too large. If negative jacobians occur with tie constraints defined, one should disable the adjustment first.
5. introduced in 26.3: Optionally check the *Reverse master* and/or *Reverse slave* box to use the opposite side of the shell surface for tie constraint.

Two halves of a beam connected with tie constraint with non-default tolerance accounting for the gap.

The same example from above with adjustment enabled - nodes are moved to close the gap.

## Cyclic symmetry

introduced in 1.0: Tie constraint can also be used to define cyclic symmetry. This allows the models exhibiting rotational periodic symmetry (repetitive circular patterns around a symmetry axis) to be analyzed using just a single representative sector. It can be particularly useful for rotors, shafts, turbines, fans, flywheels and similar parts, often in combination with centrifugal load (loading must also exhibit this form of symmetry). Cyclic symmetry can be defined by selecting the two faces of the cut for tie constraint and setting the following properties:

- Data**Cyclic Symmetry**: setting to *true* activates cyclic symmetry
- Data**Sectors**: total number of sectors, equal to 360° divided by the angle of the representative sector (e.g. 8 for 45° sector or 6 for 60° sector)
- Data**Connected Sectors**: number of sectors displayed in results, set it to the same number as Data**Sectors** if you want to visualize the whole 360° part
- Data**Symmetry Axis** - axis of cyclic symmetry - global Z-axis by default, can be moved by applying the Placement transformation to the Z versor (similar to what can be done with Part Lines - to understand how to move the symmetry axis, it might in fact be helpful to change the Placement of Part Line which is usually needed for centrifugal load anyway).

One important limitation of this feature in FEM is that boundary conditions can't be applied to the nodes of the slave surface of cyclic symmetry (slave surface in tie constraint definition) since that would cause an overconstraint. So in some cases, it might be necessary to remove the nodes lying on the edge between the face with the boundary condition and the slave surface of cyclic symmetry from the boundary condition definition. Unfortunately, FreeCAD doesn't operate on node sets and individual nodes can't be deselected so one would have to use workarounds like adding a narrow face partition as a transition between the slave surface and the surface with the boundary condition.

Analysis of a fan utilizing cyclic symmetry (only a 60° sector is modeled).

## Notes

- Just like contact, this constraint requires at least a small gap between the parts. Otherwise, the mesh will be continuous and thus there will be no need for tie constraint.
- This feature uses the *TIE card in CalculiX.
- introduced in 1.0: Cyclic symmetry also uses the *CYCLIC SYMMETRY MODEL card in CalculiX.

Contact Constraint Spring Boundary Condition FEM FEM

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
