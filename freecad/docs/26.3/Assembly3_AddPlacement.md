# Assembly3 AddPlacement
<!-- source: https://wiki.freecad.org/Assembly3_AddPlacement | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Add ZY workplane Add Origin Assembly3

| Assembly3 AddPlacement |
| Menu location |
|---|
| Assembly3 → Workplane and origin → Add placement |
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

The Add placement command adds a Placement to an active assembly.

A Placement object will be created inside the Parts container of the assembly tree and a related placement item will be placed in the 3D view. It is placed at the assembly's origin and inherits the orientation of the assembly's local coordinate system, if the Assembly object was selected directly.

Left: Tree view. Right: A placement near the assembly origin (shown as file origin here)

The assembly can also be selected indirectly by some item belonging to the assembly. Then the placement is placed at the item's origin and inherits the orientation of this item's local coordinate system.

Valid items are e.g. elements, bodies, vertexes, edges, faces, origins, workplanes, and other placements from either the Tree view or the 3D view.

## Usage

1. Activate the **Add placement** command using one of the following:

  - The Add placement button.
  - The **Assembly3 → Workplane and origin →  Add placement** menu option.

Add ZY workplane Add Origin Assembly3 User documentation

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
