# CAM experimental
<!-- source: https://wiki.freecad.org/CAM_experimental | version: 26.3 | category: User_Documentation -->

## Description

The CAM Workbench contains a set of hidden commands. They are hidden by default because they are experimental. A command can be considered experimental for any of the following reasons:

- It is incomplete.
- It is bug-ridden.
- It is unstable.
- It does not produce correct, stable, safe, paths.
- It is not a standard, regularly used command in the traditional CAM workflow.
- It is mature but has not yet been moved to the standard tool list.
- ... other reasons.

## Enable experimental commands

To access the hidden experimental commands of the CAM Workbench, the user must enable them.

### Enable CAM Surface and CAM Waterline commands

1. Open the Preferences Editor via **Edit → Preferences**.
2. Go to the **CAM → Advanced** page.
3. Check the **Enable OCL dependent features** checkbox.
4. Restart FreeCAD.

### Enable other experimental commands

1. Open the Parameter Editor via **Tools → Edit Parameters**.
2. Once in the editor the path is **BaseApp → Preferences → Mod → CAM**.
3. Right-click in the parameter list area and select **New → New Boolean item** from the context menu.
4. Name the new parameter: `EnableExperimentalFeatures` (case-sensitive).
5. Set it to: `True`.
6. Save the settings.
7. Restart FreeCAD.

## Additional Information

Read more about the specific experimental commands on the wiki pages that link to this one.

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
CAM

- **Project Commands:** New Job, Work Plane, Sanity Check, Post Process, Post Process Selected, Export Template

---

- **Tool Commands:** CAM Simulator, Legacy CAM Simulator, Inspect Toolpath, Finish Selecting Loop, Toggle Operation, ToolBit Library Manager, Add toolbit…

---

- **Basic Operations:** Profile, Pocket Shape, Mill Facing, Helix, Adaptive, Slot, Drilling, Thread Milling, Engrave, Deburr, Vcarve, Flute

---

- **3D Operations:** 3D Pocket, 3D Surface, Waterline

---

- **Path Dressup:** Array, Axis Map, Boundary, Boundary2, Dogbone, Drag Knife, Lead In/Out, Mirror, Plunge Milling, Ramp Entry, Tag, Z Depth Correction

---

- **Supplemental Commands:** Comment, Stop, Custom, Probe, Path from Shape

---

- **Path Modification:** Copy Operation, Array, Simple Copy

---

- **Miscellaneous:** Area, Area Workplane

---

- **Utils:** Property Bag

---

- **ToolBit architecture:** Tools, ToolShape, ToolBit, ToolBit Library, ToolController

---

- **Additional:** Preferences, Scripting
