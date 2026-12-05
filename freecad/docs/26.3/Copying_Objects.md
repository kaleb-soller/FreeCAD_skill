# Copying Objects
<!-- source: https://wiki.freecad.org/Copying_Objects | version: 26.3 | category: User_Documentation -->

## Overview

Like many other computer programs FreeCAD has the ability to cut, copy and paste objects. Document objects may be freely copied within a document or between documents using the Std Copy, Std Paste and Std DuplicateSelection commands.

Please consider that the copy-pasted objects are not dependent on the original. If you want dependent clones please use Draft Workbench's Clone or Part Design Workbench's Clone. If you need neither a dependent clone nor a parametric replica, you may also use Part Workbench's Simple Copy. For patterned clones, please look into the Other Methods section of this page.

## Copying Linked Objects

If an object to be copied has links to object(s) not in the selection, FreeCAD will ask if the unselected objects should be included in the copy operation.

## Finding and Positioning Pasted Object(s)

After a copy-paste operation, it may not be obvious where the new objects are located in the 3D View. That is because the new objects have the same Placement property as their originals. Toggle the Visibility property (Spacebar) to hide the originals and then move the copies to their correct position, for example using Std TransformManip or Std Placement.

## Other Methods

Like most things in FreeCAD, there are many ways of making a copy. For more ideas, look at:

- PartDesign: PartDesign Mirrored, PartDesign LinearPattern, PartDesign PolarPattern, PartDesign CircularPattern, PartDesign PathPattern, PartDesign PointPattern, MultiTransform
- Part: Mirror, Create simple copy
- Draft: Offset, Scale, Array, PathArray, Clone, Mirror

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
