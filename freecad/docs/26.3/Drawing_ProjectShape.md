# Drawing ProjectShape
<!-- source: https://wiki.freecad.org/Drawing_ProjectShape | version: 26.3 | category: User_Documentation -->

Save sheet Drawing Workbench The **Drawing Workbench** is no longer included after version 0.20.
 The TechDraw Workbench is its more advanced replacement.

| Drawing ProjectShape |
| Menu location |
|---|
| Drawing → Project shape |
| Workbenches |
|---|
| Drawing |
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

This tool creates a projection of the selected object (Source) in the 3D view.

## Usage

|  | 1. Select an object in the 3D view or in the project tree 2. from the Drawing menu, click **Project shape** 3. set the desired options in the Task Dialog 4. click OK A projection object (**objectname_proj**) will be added to the project. For subsequent projections of the same Source object, the projection object will be named **objectname_projXXX**, where **XXX** is a three digit number. |

### Edit an existing projection

|  | The projection parameters can be edited in the Property editor. Base - Data**Label** : - Data**Placement** : Projection - Data**Direction** : defines the direction of the projection. This is the normal vector of the projection plane. For example, to project the object onto the xy plane, use (0,0,1). To reverse the projection, use negative values. - Data**HCompound** : - Data**Iso Line HCompound** : - Data**Iso Line VCompound** : - Data**Out Line HCompound** : - Data**Out Line VCompound** : - Data**Rg1 Line HCompound** : - Data**Rg1 Line VCompound** : - Data**Rg NLine HCompound** : - Data**Rg NLine VCompound** : - Data**Source** : the object being projected - Data**VCompound** : |

Save sheet Drawing Workbench Drawing

- **Tools:** Open SVG, New A3 page, View, Annotation, Clip, Open browser, Ortho views, Symbol, Draft Drawing, Spreadsheet view, Save, Project shape

---

- **Additional:** Drawing Dimensioning Addon; Drawing programming documentation, Drawing API example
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
