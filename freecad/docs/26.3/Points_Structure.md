# Points Structure
<!-- source: https://wiki.freecad.org/Points_Structure | version: 26.3 | category: User_Documentation -->

Convert Merge Points

| Points Structure |
| Menu location |
|---|
| Points → Structured Point Cloud |
| Workbenches |
|---|
| Points |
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

The **Points Structure** command creates a structured point cloud from the points of an existing scattered point cloud. A structured point cloud has the advantage that tessellation is much easier.

The command only works for point clouds whose points, when viewed from a certain direction, are organized in a regular 2D grid. These point clouds are typically produced by structured-light 3D scanners and do not have undercuts. For complex objects, point clouds from many different view directions have to be combined.

## Usage

1. The command assumes that the view direction of the point cloud is parallel to the Z axis of the global coordinate system. If this is not the case: adjust the point cloud object's Data**Placement** accordingly.
2. Select the point cloud object.
3. There are several ways to invoke the command:

  - Press the Structured Point Cloud button.
  - Select the **Points →  Structured Point Cloud** option from the menu.

## Properties

See Points Convert.

Convert Merge Points Points

- **Tools:** Convert to Points, Structured Point Cloud, Import Points, Export Points, Cut Point Cloud, Merge Point Clouds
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
