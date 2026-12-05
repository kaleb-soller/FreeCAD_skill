# Std View Menu
<!-- source: https://wiki.freecad.org/Std_View_Menu | version: 26.3 | category: User_Documentation -->

Std Edit Menu Std Tools Menu Std Base Std Base icon

## Introduction

The **Std View Menu** is one of the 7 sub-menus in the standard menu:

File Edit View Tools Macro Windows Help

The View menu provides tools to change the 3D View and the view properties of objects in the model, and tools related to the display of interface components.

## Tools

The following tools are available in this menu:

- New 3D View: Creates a new 3D View.

- Orthographic View: Switches to orthographic view mode.

- Perspective View: Switches to perspective view mode.

- Fullscreen: Toggles the main window's fullscreen mode.

- Standard Views

  - Fit All: Fits all visible objects inside the view.
  - Fit Selection: Fits selected objects inside the view.
  - Align to Selection: Aligns the view with the selection. introduced in 1.0
  - Axonometric

    - Isometric: Switches to an isometric view.
    - Dimetric: Switches to a dimetric view.
    - Trimetric: Switches to a trimetric view.

  - Home: Switches to the default home view.
  - Front: Switches to the front view.
  - Top: Switches to the top view.
  - Right: Switches to the right view.
  - Rear: Switches to the rear view.
  - Bottom: Switches to the bottom view.
  - Left: Switches to the left view.
  - Rotate Left: Rotates the view to the left.
  - Rotate Right: Rotates the view to the right.
  - Store Working View: Stores the camera settings of the active 3D View in its working view.
  - Recall Working View: Recalls the active 3D View's stored working view.

- Freeze Display

  - Save Views…: Saves frozen views in a file.
  - Load Views…: Loads frozen views from a file.
  - Freeze View: Stores the current view in a frozen view.
  - Clear Views: Deletes all frozen views.

- Draw Style

  - As Is: Switches the draw style to: As is.
  - Points: Switches the draw style to: Points.
  - Wireframe: Switches the draw style to: Wireframe.
  - Hidden Line: Switches the draw style to: Hidden line.
  - No Shading: Switches the draw style to: No shading.
  - Shaded: Switches the draw style to: Shaded.
  - Flat Lines: Switches the draw style to: Flat lines.

- Bounding Box: Toggles the bounding box highlighting mode.

- Zoom

  - Zoom In: Zooms the view in.
  - Zoom Out: Zooms the view out.
  - Box Zoom: Zooms the view in on a rectangular area.

- Document Window

  - Docked: Docks a 3D View.
  - Undocked: Undocks a 3D View.
  - Fullscreen: Toggles a 3D View's fullscreen mode.

- Issue Camera Position: Prints camera settings in the Report View and the Python Console.

- Toggle Axis Cross: Toggles the axis cross.

- Clipping View: Temporarily clips objects.

- Texture Mapping: Temporarily maps a texture onto all objects.

- Visibility

  - Toggle Visibility: Toggles the visibility of selected objects.
  - Show Selection: Shows selected objects.
  - Hide Selection: Hides selected objects.
  - Select Visible Objects: Selects all visible objects.
  - Toggle All Objects: Toggles the visibility of all objects.
  - Show All Objects: Shows all objects.
  - Hide All Objects: Hides all objects.
  - Toggle Selectability: Toggles the selectability of objects.

- Toggle Navigation/Edit Mode: Toggles between navigation mode and edit mode.

- Material: Sets the material of selected objects. *-- Available if the Material Workbench has been loaded directly or indirectly (via for example the Part Workbench or the PartDesign Workbench).* introduced in 1.0

- Appearance: Sets the display properties of selected objects. *-- Available if the Material Workbench has been loaded directly or indirectly (via for example the Part Workbench or the PartDesign Workbench).*

- Random Color: Applies a random diffuse color to objects.

- Appearance per Face: Sets the display properties of selected faces. *-- Available if the Part Workbench or the PartDesign Workbench is active.*

- Toggle Transparency: Toggles the transparency of selected objects. introduced in 1.0

- Workbench *-- Select a workbench from the submenu.*

- Toolbars *-- Each toolbar can be switched on or off in the submenu.*

  - File
  - Edit
  - Clipboard
  - Workbench
  - Macro
  - View
  - Individual Views introduced in 1.0
  - Structure
  - Help
  - … If the current workbench has toolbars they appear here.
  - Lock Toolbars: If switched on toolbars are not movable. introduced in 1.0

- Panels *-- Each panel can be switched on or off in the submenu.*

  - Tree View *-- Available as a separate panel if Tree View and Property View mode is `Independent`.*
  - Property View *-- Idem.*
  - Model *-- Combines the Tree View and the Property View in a single panel. Available if Tree View and Property View mode is `Combined`.*
  - Selection View
  - Python Console
  - Report View
  - Tasks
  - DAG View *-- Not available by default, see DAG View.*

- Overlay Docked Panel introduced in 1.0

  - Toggle Overlay for All Panels: Toggles overlay mode for all docked windows.
  - Toggle Transparent Panels: Toggles transparent mode for all docked overlay windows. This makes the docked windows stay transparent at all times.
  - Toggle Overlay: Toggles overlay mode for the docked window under the cursor.
  - Toggle Transparent Mode: Toggles transparent mode for the docked window under cursor. This makes the docked window stay transparent at all times.
  - Bypass Mouse Events in Overlay Panels: Bypasses all mouse events in docked overlay windows.
  - Toggle Left: Shows/hides the left overlay panel.
  - Toggle Right: Shows/hides the right overlay panel.
  - Toggle Top: Shows/hides the top overlay panel.
  - Toggle Bottom: Shows/hides the bottom overlay panel.

- Toggle Bottom Panels: Shows/hides the bottom panels (usually Report View and Python Console). introduced in 26.3

- Link Navigation

  - Go to Linked Object: Selects the linked object and switches to its document.
  - Go to Deepest Linked Object: Selects the deepest linked object and switches to its document.
  - Select All Links: Selects all links to an object.

- Tree View Actions

  - Sync View: Toggles the Tree View SyncView mode.
  - Sync Selection: Toggles the Tree View SyncSelection mode.
  - Sync Placement: Toggles the Tree View SyncPlacement mode.
  - Preselection: Toggles the Tree View PreSelection mode.
  - Record Selection: Toggles the Tree View RecordSelection mode.
  - Single Document: Switches the Tree View to SingleDocument mode.
  - Multi Document: Switches the Tree View to MultiDocument mode.
  - Collapse/Expand: Switches the Tree View to CollapseDocument mode.
  - Initiate Dragging: Initiates a drag operation for selected objects in the Tree View.
  - Go to Selection: Scrolls the Tree View to the first created object in a 3D View selection.
  - Selection Back: Restores the previous Tree View selection.
  - Selection Forward: Restores the next Tree View selection.

- Status Bar: Toggles the display of the Status Bar.

Std Edit Menu Std Tools Menu Std Base Std Base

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
