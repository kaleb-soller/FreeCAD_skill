# CAM Helix
<!-- source: https://wiki.freecad.org/CAM_Helix | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. Pocket Shape Adaptive CAM

| CAM Helix |
| Menu location |
|---|
| CAM → Helix |
| Workbenches |
|---|
| CAM |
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

The CAM Helix command appends a helical clearing operation to the Job. Clockwise Helix outputs (G2) G-Code commands. Counterclockwise outputs (G3) G-Code commands. Step Over percentage specifies the concentric step-over as a percentage of the Tool diameter. One or more helical paths will be created at progressively different diameters, to clear the hole.

## Usage

- Select the CAM Workbench.
- Select the  icon or CAM →  Helix from the top menu. This opens the  Helix configuration panel.
- You will be prompted with a **Choose a Tool Controller** pop-up window to select a Tool Controller. In older versions, in the  Operation tab, choose a Tool controller and confirm by pressing Apply.
- Open the Base Geometry tab. All available holes compatible with the Helix tool in the Job Model will be selectable for processing. In the 3D View select the holes by their edge or wall face and add them with the Add button. Check that they appear in the list. Confirm that the list matches the holes that are intended for processing.
- To remove holes select them in the list and press the Remove button.
- Ensure Start Depth, Final Depth and the helix pitch and ramp limits are correct, and adjust if not.
- Ensure Safe and Clearance Heights are correct.
- In the Operation tab, specify the helix Starting surface (outside/inside), cutting Direction (climb/conventional), and Step Over percentage.
- Click Apply to create or update the path, OK to apply and close the panel, or Cancel to abort and close the panel.

## Options

**Extra Offset** adds a margin of material to be left unmachined. This is typically to allow a light finishing pass as a separate operation.

introduced in 26.3: **Max Pitch** replaces *Pitch* of Helix and limits the maximum helix pitch when non-zero.

Helix **Max Ramp Angle** limits the ramp-entry angle when non-zero. The pitch is calculated for each helix radius.

**Start Radius** is not available in the *Helix* task panel but can be edited directly in the Property View.

This is the radius of material remaining at the center. By default it is zero, giving a path where the tool just touches the axis of the hole. This produces a central path cutting a hole twice the size of the tool diameter.

If this parameter is set to a negative value, it can allow a smaller helix radius. For example, a negative radius equal to the tool radius will produce a zero radius helix: a.k.a. plunge cut with the endmill, should the tool be suitable. This will work as a first cut in a multi-pass operation but attempting to make a helix path with a tool the same size as the hole in the model is rejected.

## Comments

- The helix pitch limit is not respected exactly. It is always rounded to give a complete number of turns from Start Depth to Final Depth.
- Similarly Step Over is not respected exactly. It is always rounded to give a number of equal steps.

The feedrate parameter is constant across all cuts and is based on the position of the tool's axis, thus actual feedrate of the cutting edge of the tool can vary considerably between the inner most cut and the outside surface. If the job dimensions produce a path diameter smaller than the tool diameter, this can lead to much faster cutting speeds than the feedrate given for the tool in the tool controller. This may need to considered when selecting "feed and speeds" in the tool controller for the job.

Also the current implementation only uses the horizontal tool speed for helix paths, even in the case where a tight spiral maybe nearly a vertical cut.

## Properties

### Data

Empty

### View

Empty

## Scripting

See also: FreeCAD Scripting Basics.

Example:

```
#Place code example here.

```

Pocket Shape Adaptive CAM CAM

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
