# OpenSCAD ScaleMeshFeature
<!-- source: https://wiki.freecad.org/OpenSCAD_ScaleMeshFeature | version: 26.3 | category: User_Documentation -->

Mirror Mesh Feature Resize Mesh Feature OpenSCAD

| OpenSCAD ScaleMeshFeature |
| Menu location |
|---|
| OpenSCAD → Scale Mesh Feature |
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
| Mesh Scale |
|  |

## Description

Creates a new scaled mesh object with independent scaling for each axis.

## Usage

1. Select the mesh object to be scaled.
2. Select the **OpenSCAD →  Scale Mesh Feature** option from the menu.
3. Enter scaling value.
4. A new mesh object is created and scaled, the original object is rendered hidden.

## Limitations

- The new mesh object is not parametric to the original mesh object, which means any changes to the original object do not get reflected in the new scaled object.

## Notes

- The function does not modify the existing mesh, but returns a new mesh.

## Scripting

The function can be accessed via Python:

```
import OpenSCADUtils
import Mesh
#this assumes an existing object in the document named "Mesh" that you wish to scale
original_mesh = App.ActiveDocument.Mesh
scaled_mesh = OpenSCADUtils.scalemesh(original_mesh.Mesh, FreeCAD.Base.Vector(1,0,0))
Mesh.show(scaled_mesh)

```

Mirror Mesh Feature Resize Mesh Feature OpenSCAD OpenSCAD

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
