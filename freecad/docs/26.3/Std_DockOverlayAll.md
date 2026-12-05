# Std DockOverlayAll
<!-- source: https://wiki.freecad.org/Std_DockOverlayAll | version: 26.3 | category: User_Documentation -->

Workbench DockOverlayTransparentAll Std View Menu

| Std DockOverlayAll |
| Menu location |
|---|
| View → Overlay Docked Panel → Toggle Overlay for All Panels |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| F4 |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Std DockOverlayTransparentAll, Std DockOverlayToggle |
|  |

## Description

The **Std DockOverlayAll** command toggles the overlay mode on or off for all docked panels simultaneously.

Overlay mode provides a way to maximize the space available for 3D Views by transforming docked panels (like the Combo View and Report View) into transparent floating widgets. When activated, these panels float on top of the main window, allowing the 3D View to expand into the space they previously occupied. The panels become fully opaque and usable when the mouse cursor hovers over them, and transparent again when the cursor moves away. This allows for interacting with the 3D model "through" the transparent panel.

## Usage

1. There are several ways to invoke the command:

  - Select the **View → Overlay Docked Panel → Toggle Overlay for All Panels** option from the menu.
  - Use the keyboard shortcut: F4.

## Preferences

The appearance of the overlay panels is controlled by stylesheets. This can be configured in two ways:

- **Automatic detection**: The system will automatically select an overlay theme based on the user's application theme. If your main theme (set in **Edit → Preferences → Display → UI → Style sheet (advanced)**) is detected as "light", a light-style overlay is used. Otherwise, a dark-style overlay is used. This works for most users without any configuration.
- **Manual override**:

  - A built-in style sheet can be selected via **Edit → Preferences → Display → UI → Overlay style sheet**.
  - For advanced control, the stylesheet can be specified using the Parameter Editor.

    1. Select the **Tools → Edit Parameters** option from the menu.
    2. Navigate to the following subgroup: **BaseApp → Preferences → MainWindow**.
    3. Find the string parameter named `OverlayActiveStyleSheet` or create it if required.
    4. Change its value to the name of a different built-in stylesheet (e.g., `Light Theme + Light Background.qss`) or to the full path of a custom `.qss` file.

Workbench DockOverlayTransparentAll Std View Menu Std Base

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
