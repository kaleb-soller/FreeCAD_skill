# Std Edit Menu
<!-- source: https://wiki.freecad.org/Std_Edit_Menu | version: 26.3 | category: User_Documentation -->

Std File Menu Std View Menu Std Base Std Base icon

## Introduction

The **Std Edit Menu** is one of the 7 sub-menus in the standard menu:

File Edit View Tools Macro Windows Help

The Edit menu provides tools to change the model.

## Tools

The following tools are available in this menu:

*The order of the tools matches the version 26.3 menu.*

- Undo: Undoes one action.

- Redo: Redoes a previously undone action.

- Cut: Copies spreadsheet cells to the Clipboard and clears them.

- Copy: Copies objects to the Clipboard.

- Paste: Pastes objects from the Clipboard into the document.

- Duplicate Object: Duplicates objects within the document. *-- If the PartDesign Workbench is active the PartDesign DuplicateSelection tool (introduced in 1.0) appears here instead.*

- Delete: Deletes selected objects.

- Recompute: Recomputes the document.

- Box Selection: Selects objects from a rectangular area.

- Box Element Selection: Selects subelements from a rectangular area.

- Select All: Selects all objects.

- Transform: Transforms an object in the 3D View.

- Placement: Opens the Placement task panel for an object.

- Align To…: Aligns an object in relation to a fixed reference object.

- Send to Python Console: Creates variables in the Python Console referencing an object.

- Properties: Displays the Property View panel. introduced in 1.0

- Toggle Edit Mode: Activates or deactivates an object's edit mode.

- Edit Mode: Defines the edit mode to be used when an object is double-clicked in the Tree View.

- Create: introduced in 26.3

:

- New Part: Creates a new part and makes it active.

:

- New Group: Creates a new group.

:

- Variable Set: Creates a set of properties that can be used as variables in expressions. introduced in 1.0

:

- Annotation Label: creates an annotation label at the selected location. introduced in 26.3

:

- Datums: introduced in 1.1

:
:

- Coordinate System: Creates a coordinate system object that can be attached to other objects. introduced in 1.1

:
:

- Datum Plane: Creates a datum plane object that can be attached to other objects. introduced in 1.1

:
:

- Datum Line: Creates a datum line object that can be attached to other objects. introduced in 1.1

:
:

- Datum Point: Creates a datum point object that can be attached to other objects. introduced in 1.1

:

- Link Actions:

:
:

- Make Link: Creates a link.

:
:

- Make Sub-Link: Creates a sub-object or sub-element link.

:
:

- Replace With Link: Replaces object(s) with new link(s).

:
:

- Unlink: Replaces link(s) with their linked object(s).

:
:

- Import Links: Imports selected external link(s).

:
:

- Import All Links: Imports all external link(s).

:

- Text Document: Creates an object capable of holding text.

- Preferences: Opens the Preferences Editor. *-- On MacOS this menu option may be located in the FreeCAD menu instead of the Edit menu.*

Std File Menu Std View Menu Std Base Std Base

- **File:** New Document, Open, Open Recent, Close, Close All, Save, Save As, Save Copy, Save All, Revert, Import, Export,Merge Document, Document Information, Print, Print Preview, Export PDF, Exit

---

- **Edit:**

  - **Miscellaneous:** Undo, Redo, Cut, Copy, Paste, Duplicate Object, Delete, Recompute, Box Selection, Box Element Selection, Select All, Transform, Placement, Align To, Send to Python Console, Properties, Toggle Edit Mode, Edit Mode, Preferences
  - **Create:** New Part, New Group, Variable Set, Annotation Label, Text Document

    - **Datums:** Coordinate System, Datum Plane, Datum Line, Datum Point
    - **Link Actions:** Make Link, Make Sub-Link, Replace With Link, Unlink, Import Link, Import All Links

---

- **View:**

  - **Miscellaneous:** New 3D View, Orthographic View, Perspective View, Fullscreen, Bounding Box, Toggle Axis Cross, Clipping View, Texture Mapping, Toggle Navigation/Edit Mode, Material, Appearance, Random Color, Appearance per Face, Toggle Transparency, Workbench, Status Bar
  - **Standard Views:** Fit All, Fit Selection, Align to Selection, Isometric, Dimetric, Trimetric, Home, Front, Top, Right, Rear, Bottom, Left, Rotate Left, Rotate Right, Store Working View, Recall Working View
  - **Freeze Display:** Save Views, Load Views, Freeze View, Clear Views
  - **Draw Style:** As Is, Points, Wireframe, Hidden Line, No Shading, Shaded, Flat Lines
  - **Stereo:** Stereo Red/Cyan, Stereo Quad Buffer, Stereo Interleaved Rows, Stereo Interleaved Columns, Stereo Off, Issue Camera Position
  - **Zoom:** Zoom In, Zoom Out, Box Zoom
  - **Document Window:** Docked, Undocked, Fullscreen
  - **Visibility:** Toggle Visibility, Show Selection, Hide Selection, Select Visible Objects, Toggle All Objects, Show All Objects, Hide All Objects, Toggle Selectability
  - **Toolbars:** File, Edit, Clipboard, Workbench, Macro, View, Individual Views, Structure, Help, Lock Toolbars
  - **Panels:** Tree View, Property View, Model, Selection View, Python Console, Report View, Tasks, DAG View
  - **Overlay Docked Panel:** Toggle Overlay for All Panels, Toggle Transparent Panels, Toggle Overlay, Toggle Transparent Mode, Bypass Mouse Events in Overlay Panels, Toggle Left, Toggle Right, Toggle Top, Toggle Bottom
  - **Link Navigation:** Go to Linked Object, Go to Deepest Linked Object, Select All Links
  - **Tree View Actions:** Sync View, Sync Selection, Sync Placement, Preselection, Record Selection, Single Document, Multi Document, Collapse/Expand, Initiate Dragging, Go to Selection, Selection Back, Selection Forward

---

- **Tools:** Addon Manager, Measure, Clarify Selection, Quick Measure, Units Converter, Load Image, Save Image, View Turntable, Scene Inspector, Dependency Graph, Export Dependency Graph, Document Utility, Edit Parameters, Customize

---

- **Macro:** Record Macro, Macros, Recent Macros, Execute Macro, Attach to Remote Debugger, Debug Macro, Stop Debugging, Step Over, Step Into, Toggle Breakpoint

---

- **Windows:** Next, Previous, Tile, Cascade, Choose Open Window

---

- **Help:** What's This, Start Page, Users Documentation, FreeCAD Forum, Report an Issue, Restart in Safe Mode, Developers Handbook, Python Modules Documentation, FreeCAD Website, Donate to FreeCAD, About FreeCAD

---

- **Additional:**

  - **Miscellaneous:** Recompute, Link Group, Select All Instances, Toggle Suppressed, Toggle Freeze
  - **Selection Filter:** Vertex Selection, Edge Selection, Face Selection, No Selection Filters
  - **Expression Actions:** Copy Selected, Copy Active Document, Copy All Documents, Paste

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
