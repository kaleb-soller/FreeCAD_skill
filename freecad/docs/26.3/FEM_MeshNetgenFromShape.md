# FEM MeshNetgenFromShape
<!-- source: https://wiki.freecad.org/FEM_MeshNetgenFromShape | version: 26.3 | category: User_Documentation -->

Constant Vacuum Permittivity Mesh From Shape by Gmsh FEM

| FEM MeshNetgenFromShape |
| Menu location |
|---|
| Mesh → Mesh From Shape by Netgen |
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
| All |

## Description

For a finite element analysis, the geometry needs to be discretized into a FEM Mesh. This command uses Netgen (which needs to be installed on the system) to generate the mesh. Netgen meshes are not supported by Elmer.

Depending on your operating system and installation package, Netgen might be bundled with FreeCAD or not. For further information see FEM Install.

introduced in 1.0: The refactored Netgen mesher is available. It can be activated in the preferences and is installed via Python bindings as explained on the aforementioned FEM Install page.

## Usage

1. Select the shape you want to analyze. For a volume, this needs to be solid or compsolid. A compsolid is necessary if your part is made from multiple materials (a compsolid can be created with the Part BooleanFragments command).
2. There are several ways to invoke the command:

  - Press the Mesh From Shape by Netgen button.
  - Select the **Mesh →  Mesh From Shape by Netgen** option from the menu.

3. Optionally, set the max/min element size (the default setting usually creates meshes that are too coarse) and element order (using the *Second Order* checkbox).
4. Optionally, change the *Fineness* to one of the predefined choices or choose *UserDefined* and manually edit the parameters.
5. Click the Run button to generate the mesh. introduced in 1.0: Optionally, use the Cancel button to abort meshing if using the new Netgen implementation.
6. Click the OK button to generate the mesh and close the dialogue. You can also click the Cancel button to cancel the changes or creation of the mesh object.

## Properties - Legacy Netgen

- Data**Max. Size**: Maximum size of the element in mm.
- Data**Min. Size**: introduced in 1.0: Minimum size of the element in mm.
- Data**Second order**: Second order elements contain more nodes per element. Usually, it is enough to use rougher mesh to obtain same solution precision as with the first order elements,

  - true (default); second order elements,
  - false; first order elements.

- Data**Fineness**: Offers predefined levels of mesh density.
- Data**Growth Rate**: Defines how much adjacent elements can differ in size.
- Data**Nb. Segs per Edge**: Defines the minimum number of mesh segments per edge.
- Data**Nb. Segs per Radius**: Defines the minimum number of mesh segments per radius.
- Data**Optimize**:

  - true (default): applies optimization algorithm to improve mesh quality
  - false

## Properties - Refactored Netgen

- Data**Bad Element Limit**: Limit for max element angle (150-180).
- Data**Base Element Np**: If non-zero, baseelement must have BaseElementlNp points.
- Data**Block Fill**: If enabled, block filling is performed.
- Data**Check Chart Boundary**: If enabled, chart boundary is checked.
- Data**Check Impossible**
- Data**Check Overlap**: If enabled, overlapping surfaces are checked.
- Data**Check Overlapping Boundary**: If enabled, overlapping surface mesh is checked before volume meshing.
- Data**Close Edge Factor**: Factor to restrict meshing based on close edges.
- Data**Curvature Safety**: Safety factor for curvatures (elements per radius).
- Data**Delaunay**: If enabled, Delaunay algorithm is used for 3D meshing.
- Data**Delaunay2d**: If enabled, Delaunay algorithm is used for 2D meshing.
- Data**Element Order**: High order element curvature.
- Data**Element Size Weight**: Weight of element size with respect to element shape.
- Data**End Step**: Last step:

  - AnalyzeGeometry
  - MeshEdges
  - MeshSurface
  - OptimizeSurface
  - MeshVolume
  - OptimizeVolume

- Data**Fill Distance**: Block filling up to distance.
- Data**Fineness**: Offers predefined levels of mesh density:

  - VeryCoarse
  - Coarse
  - Moderate
  - Fine
  - VeryFine
  - UserDefined

- Data**Give Up Tolerance**: Give up quality class for 3D meshing.
- Data**Give Up Tolerance2d**: Give up quality class for 2D meshing.
- Data**Give Up Tolerance Open Quads**: Give up quality class for closing open quads, greater than 100 for free pyramids.
- Data**Glue**: introduced in 1.1: Glue shapes to get a conformal mesh.
- Data**Growth Rate**: Grading for local h.
- Data**Heal Shape**: If enabled, shape is healed before meshing.
- Data**Invert Tets**
- Data**Invert Trigs**
- Data**Local H**: If enabled, uses local h.
- Data**Max Outer Steps**: Maximum outer steps.
- Data**Max Size**: Maximum size of the element in mm.
- Data**Min Size**: Minimum size of the element in mm.
- Data**Only3d Domain Nr**
- Data**Optimization Error Power**: Power of error to approximate max error optimization.
- Data**Optimization Steps2d**: Number of 2D optimization steps.
- Data**Optimization Steps3d**: Number of 3D optimization steps.
- Data**Optimize2d**: 2D optimization strategy.
- Data**Optimize3d**: 3D optimization strategy.
- Data**Parallel Meshing**: If enabled, uses parallel meshing.
- Data**Quad Dominated**: If enabled, uses quad dominated surface meshing.
- Data**Relinner Safety**: Radius of active environment (times h).
- Data**Safety**: Radius of local environment (times h).
- Data**Second Order**: If enabled, uses second order element meshing.
- Data**Second Order Linear**: If enabled, second order nodes are created by linear interpolation.
- Data**Segments Per Edge**: Minimum number of segments per edge.
- Data**Sloppy**: Quality tolerances are handled less careful.
- Data**Star Shape Class**: Class starting star-shape filling.
- Data**Start In Surface**: If enabled, starts surface meshing from everywhere in surface.
- Data**Start Step**: First step:

  - AnalyzeGeometry
  - MeshEdges
  - MeshSurface
  - OptimizeSurface
  - MeshVolume
  - OptimizeVolume

- Data**Try Hexes**: If enabled, tries hexahedral elements.
- Data**Use Local H**: If enabled, uses local H.
- Data**ZRefine**: introduced in 1.1: Z-refinement for extruded shapes, can create extruded hex meshes when combined with the *Quad Dominated* property. Will work only for first-order meshes (unless the generated elements are all hexahedrons):

  - No - Z-refinement is disabled
  - Regular - all elements have the same height
  - Custom - the height of each element must be specified

- Data**ZRefine Direction**: introduced in 1.1: Z-refinement direction (change if the shape is extruded in a direction other than the Z-axis).
- Data**ZRefine Size**: introduced in 1.1: Z-refinement size (element height) given as a fraction of the shape size (total height). For a regular partition, only one value is needed.

Constant Vacuum Permittivity Mesh From Shape by Gmsh FEM FEM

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
