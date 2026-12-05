# Mesh TrimByPlane
<!-- source: https://wiki.freecad.org/Mesh_TrimByPlane | version: 26.3 | category: User_Documentation -->

PolyTrim SectionByPlane Mesh

| Mesh TrimByPlane |
| Menu location |
|---|
| Meshes → Cutting → Trim With Plane |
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
| Mesh PolyCut, Mesh PolyTrim |
|  |

## Description

The **Mesh TrimByPlane** command trims faces and parts of faces on one side of a plane from a mesh object.

## Usage

1. Select a single mesh object and a single Part plane. The (extended) plane should intersect the mesh object.
2. There are several ways to invoke the command:

  - Press the Trim With Plane button.
  - Select the **Meshes → Cutting →  Trim With Plane** option from the menu.

3. The **Trim With Plane** dialog box opens.
4. **Select the side you want to keep** by pressing one of the buttons:

  - Below
  - Above
  - Split: removes the faces and parts of faces above the plane, and creates a new mesh object containing them.

## Scripting

See also: FreeCAD Scripting Basics.

To trim a mesh with a plane use its `trimByPlane` method.

```
import FreeCAD as App
import Mesh

# Create a non-parametric box-shaped mesh:
msh = App.ActiveDocument.addObject("Mesh::Feature", "Mesh")
msh.Mesh = Mesh.createBox(30, 40, 50)
msh.ViewObject.DisplayMode = "Flat Lines"

# Define a plane by a base point and a normal vector:
pnt = App.Vector(25, 0, 0)
nor = App.Vector(0, 0, 1)

# We need to work on a copy of the msh.Mesh object:
new_msh = msh.Mesh.copy()

# Trim that copy:
new_msh.trimByPlane(pnt, nor)

# Update msh.Mesh:
msh.Mesh = new_msh

```

PolyTrim SectionByPlane Mesh Mesh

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
