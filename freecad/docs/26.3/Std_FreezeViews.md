# Std FreezeViews
<!-- source: https://wiki.freecad.org/Std_FreezeViews | version: 26.3 | category: User_Documentation -->

RecallWorkingView DrawStyle Std View Menu

| Std FreezeViews |
| Menu location |
|---|
| View → Freeze Display → … |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Std StoreWorkingView, Std RecallWorkingView, Std ViewIvIssueCamPos |
|  |

## Introduction

FreeCAD can store camera settings in up to 50 'frozen views'. The menu options that deal with frozen views can be found in the **View → Freeze Display** submenu. Frozen views are not stored in the document and, if not saved with the **Save Views…** menu option, will be lost when the FreeCAD application closes.

## Save Views

### Description

The **Save Views…** menu option saves all existing frozen views in a file with the *.cam extension.

### Usage

1. To use this option one or more frozen views must exist. A frozen view is created with the **Freeze View** menu option.
2. Select the **View → Freeze Display → Save Views…** option from the menu.
3. Enter a filename in the dialog box.
4. Press the Save button.

### Options

- Press Esc or the Cancel button to abort the command.

## Load Views

### Description

The **Load Views…** menu option loads frozen views from a file with the *.cam extension. All existing frozen views will be deleted.

### Usage

1. Select the **View → Freeze Display → Load Views…** option from the menu.
2. Press the Yes button in the Restore Views dialog box to confirm you want to lose all existing frozen views.
3. Select a file.
4. Press the Open button.

### Options

- If the Restore Views dialog box is displayed: press Esc or the No button to abort the command.
- If the file dialog box is displayed: press Esc or the Cancel button to abort the command.

## Freeze View

### Description

The **Freeze View** menu option saves the current camera settings (direction, zoom, etc.) of the 3D View in a new entry in the frozen view list. The frozen view list can contain up to 50 frozen views.

### Usage

1. There are several ways to invoke this option:

  - Select the **View → Freeze Display → Freeze View** option from the menu.
  - Use the keyboard shortcut: Shift+F.

2. The new frozen view can be selected in the **View → Freeze Display** submenu.

## Clear Views

### Description

The **Clear Views** menu option deletes all existing frozen views.

### Usage

1. Select the **View → Freeze Display → Clear Views** option from the menu.

## Restore View

### Description

For each frozen view a **Restore View** option is added with which it can be restored. The options are numbered: **Restore View 1** - **Restore View 50**.

### Usage

1. There are several ways to invoke this option:

  - Select the correct **View → Freeze Display → Restore View** option from the menu.
  - For the first 9 frozen views: use the keyboard shortcut: Ctrl+1 - Ctrl+9.

RecallWorkingView DrawStyle Std View Menu Std Base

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
