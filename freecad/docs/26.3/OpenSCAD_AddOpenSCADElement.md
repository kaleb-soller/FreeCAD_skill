# OpenSCAD AddOpenSCADElement
<!-- source: https://wiki.freecad.org/OpenSCAD_AddOpenSCADElement | version: 26.3 | category: User_Documentation -->

Explode Group Mesh Boolean OpenSCAD

| OpenSCAD AddOpenSCADElement |
| Menu location |
|---|
| OpenSCAD → Add OpenSCAD Element |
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

Add an OpenSCAD element by entering OpenSCAD code into the task panel and executing the OpenSCAD binary (requires OpenSCAD)

When **as Mesh** is selected, OpenSCAD renders a mesh.

Each time Add is pressed the OpenSCAD code is executed and elements are imported.

If OpenSCAD returns successfully, its messages are displayed as warnings in the report window. This will be the case if the path to imported, included and used files is broken. In case of undesired results it is highly recommend to have a look at the report windows, as there might be a lot of other output, created by the importer. If OpenSCAD fails, its messages will be logged as errors.

Libraries should be accessible as usual, whereas example can be reached as stated below.

```
include <../examples/example001.scad>;

```

would include the first examples also known as the OpenSCAD icon.

## Setup OpenSCAD within FreeCAD

**Note:** OpenSCAD needs to be installed on your computer before FreeCAD will have this functionality
 Install OpenSCAD in the appropriate manner for your operating system. See the OpenSCAD web site for more information.

FreeCAD needs to be told where to find the OpenSCAD executable:

- Switch to the OpenSCAD Workbench via **View → Workbench → OpenSCAD**
- Open the preferences dialog **Edit → Preferences**
- Click on "OpenSCAD" on the left plane
- Click on the button labled ... in **General Settings → General OpenSCAD Settings → OpenSCAD executable** to browse the directory or enter the path (e.g. Ubuntu based Linux distributions `/usr/bin/openscad`) directly into the line input right to the button
- Close and restart FreeCAD

: **Result:** A new OpenSCAD icon will appear on the tool bar, and in the OpenSCAD menu, in the FreeCAD OpenSCAD workbench.

Note: It is also possible to add another optional Parameter which controls the maximum sides of a polygon before it is considered a circle (fn).

FreeCAD will search for the OpenSCAD executable if the setting mentioned above is empty.

Explode Group Mesh Boolean OpenSCAD OpenSCAD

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
