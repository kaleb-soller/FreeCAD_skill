# OpenSCAD ResizeMeshFeature
<!-- source: https://wiki.freecad.org/OpenSCAD_ResizeMeshFeature | version: 26.3 | category: User_Documentation -->

Scale Mesh Feature Increase Tolerance Feature OpenSCAD

| OpenSCAD ResizeMeshFeature |
| Menu location |
|---|
| OpenSCAD → Resize Mesh Feature |
| Workbenches |
|---|
| OpenSCAD |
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

Creates a new resized mesh object with independent sizing for each axis.

## Usage

1. Select the mesh object to be resized.
2. Select the **OpenSCAD →  Resize Mesh Feature** option from the menu.
3. Enter the resizing value.
4. A new mesh object is created and resized, the original object is rendered hidden.

## Limitations

- The new mesh object is not parametric to the original mesh object, which means any changes to the original object do not get reflected in the new mirrored object.

## Notes

- The function does not modify the existing mesh, but returns a new mesh.

## Scripting

The function can be accessed via Python:

```
import OpenSCADUtils
import Mesh
#this assumes an existing object in the document named "Mesh" that you wish to mirror
original_mesh = App.ActiveDocument.Mesh
resized_mesh = OpenSCADUtils.resizemesh(original_mesh.Mesh, FreeCAD.Base.Vector(100,50,40))
#New mesh would be 100 mm on the x axis, 50 mm on the y axis, and 40 mm on the z axis.
Mesh.show(resized_mesh)

```

Scale Mesh Feature Increase Tolerance Feature OpenSCAD OpenSCAD

- **Tools:** Replace Object, Remove Objects and Children, Refine Shape Feature, Mirror Mesh Feature, Scale Mesh Feature, Resize Mesh Feature, Increase Tolerance Feature, Convert Edges to Faces, Expand Placements, Explode Group, Add OpenSCAD Element, Mesh Boolean, Hull, Minkowski Sum

---

- **Additional:** Preferences, Import OpenSCAD code, CSG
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
