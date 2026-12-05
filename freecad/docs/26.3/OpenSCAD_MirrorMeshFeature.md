# OpenSCAD MirrorMeshFeature
<!-- source: https://wiki.freecad.org/OpenSCAD_MirrorMeshFeature | version: 26.3 | category: User_Documentation -->

Refine Shape Feature Scale Mesh Feature OpenSCAD

| OpenSCAD MirrorMeshFeature |
| Menu location |
|---|
| OpenSCAD → Mirror Mesh Feature |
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
| Part Mirror |
|  |

## Description

Creates a new mirrored mesh object, mirrored about the selected axis.

## Usage

1. Select the mesh object to be mirrored.
2. Select the **OpenSCAD →  Mirror Mesh Feature** option from the menu.
3. Select the desired axis in the dialog, or enter your own custom axis to use and click OK.
4. A new mesh object is created and mirrored, the original object is rendered hidden.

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
mirrored_mesh = OpenSCADUtils.mirrormesh(original_mesh.Mesh, FreeCAD.Base.Vector(1,0,0))
Mesh.show(mirrored_mesh)

```

Refine Shape Feature Scale Mesh Feature OpenSCAD OpenSCAD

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
