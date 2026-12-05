# Assembly3 ConstraintLock
<!-- source: https://wiki.freecad.org/Assembly3_ConstraintLock | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Plane Alignment Assembly3

| Assembly3 ConstraintLock |
| Menu location |
|---|
| *None* |
| Workbenches |
|---|
| Assembly3 |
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

This tool links an object to the global coordinate system (GCS) of the assembly using the implicit coordinate system (ICS) of a selected element.
: - If a vertex is selected the coordinates of its ICS are fixed relative to the GCS.
: The object can still rotate around the vertex.
: - If a (straight) edge is selected the coordinates of its ICS and the direction of its z-axis are fixed relative to the GCS.
: The object can still rotate around the edge.
: - If a face is selected the coordinates and the orientation of its ICS are fixed relative to the GCS.
: The object is completely fixed to the GCS.

This can be used to define the fixed set in a static assembly as well as in a kinematic system.

## Usage

1. Place an object into an assembly.
2. Select one element of the object.
3. Press the Locked button.

Plane Alignment Assembly3 User documentation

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
