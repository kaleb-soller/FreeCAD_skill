# Mesh BuildRegularSolid
<!-- source: https://wiki.freecad.org/Mesh_BuildRegularSolid | version: 26.3 | category: User_Documentation -->

Scale Union Mesh

| Mesh BuildRegularSolid |
| Menu location |
|---|
| Meshes → Regular Solid |
| Workbenches |
|---|
| Mesh |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Mesh BuildRegularSolid** command creates a regular parametric solid mesh object.

## Usage

1. There are several ways to invoke the command:

  - Press the Regular Solid button.
  - Select the **Meshes →  Regular Solid** option from the menu.

2. The **Regular Solid** dialog box opens.
3. First select a mesh object type from the dropdown list:

  - ** Cube**
  - ** Cylinder**
  - ** Cone**
  - ** Sphere**
  - ** Ellipsoid**
  - ** Torus**

4. Specify the required settings. The available settings depend on the mesh object type. See Properties.
5. For meshes with curved surfaces: a higher **Sampling** value results in a finer mesh.
6. Press the Create button to create the mesh object.
7. Optionally create more mesh objects.
8. Press the Close button to close the dialog box and finish the command.

## Notes

- Mesh objects created with this command are parametric. Whenever they are recomputed, for example after changing one of their parameters, their mesh is reconstructed. This means that manipulating them with commands such as Mesh RemeshGmsh, Mesh Scale etc. usually does not make sense.

## Properties

Mesh objects created with this command inherit all Mesh Feature properties. In addition each mesh object type has a number of properties to control its parametric behavior:

###  Cube

#### Data

Cube

- Data**Height** (`FloatConstraint`): the height of the cube.
- Data**Length** (`FloatConstraint`): the length of the cube.
- Data**Width** (`FloatConstraint`): the width of the cube.

###  Cylinder

#### Data

Base

- Data**Closed** (`Bool`): if set to `false`, the planar ends of the cylinder are left open.
- Data**Edge Length** (`FloatConstraint`): the edge length of the faces in the mesh.
- Data**Length** (`FloatConstraint`): the length of the cylinder.
- Data**Radius** (`FloatConstraint`): the radius of the cylinder.
- Data**Sampling** (`IntegerConstraint`): the number of faces along the curved surface.

###  Cone

#### Data

Base

- Data**Closed** (`Bool`): if set to `false`, the planar end(s) of the cone are left open.
- Data**Edge Length** (`FloatConstraint`): the edge length of the faces in the mesh.
- Data**Length** (`FloatConstraint`): the length of the cone.
- Data**Radius 1** (`FloatConstraint`): the first radius of the cone. Can be `0`.
- Data**Radius 2** (`FloatConstraint`): the second radius of the cone. Can be `0`.
- Data**Sampling** (`IntegerConstraint`): the number of faces along the curved surface.

###  Sphere

#### Data

Base

- Data**Radius** (`FloatConstraint`): the radius of the sphere.
- Data**Sampling** (`IntegerConstraint`): the number of faces along both directions of the curved surface.

###  Ellipsoid

#### Data

Base

- Data**Radius 1** (`FloatConstraint`): the first radius of the ellipsoid.
- Data**Radius 2** (`FloatConstraint`): the second radius of the ellipsoid.
- Data**Sampling** (`IntegerConstraint`): the number of faces along both directions of the curved surface.

###  Torus

#### Data

Base

- Data**Radius 1** (`FloatConstraint`): the first (main) radius the torus.
- Data**Radius 2** (`FloatConstraint`): the second radius of the torus.
- Data**Sampling** (`IntegerConstraint`): the number of faces along both directions of the curved surface.

Scale Union Mesh Mesh

- **Miscellaneous:** Import Mesh, Export Mesh, Mesh From Shape, Regular solid, Unwrap Mesh, Unwrap Face
- **Modifying:** Harmonize Normals, Flip Normals, Fill Holes, Close Holes, Add Triangle, Remove Components, Remove Components Manually, Smooth, Refinement, Decimate, Scale

---

- **Boolean:** Union, Intersection, Difference
- **Cutting:** Cut, Trim, Trim With Plane, Section From Plane, Cross-Sections
- **Components and segmentation:** Merge, Split by Components, Segmentation, Segmentation From Best-Fit Surfaces

---

- **Analyze:** Evaluate and Repair, Face Info, Curvature Plot, Curvature Info, Evaluate Solid, Bounding Box Info
- **Additional:** Import Export Preferences, OpenSCAD Workbench, Mesh Scripting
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
