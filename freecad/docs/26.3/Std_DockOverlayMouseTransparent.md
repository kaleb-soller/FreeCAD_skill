# Std DockOverlayMouseTransparent
<!-- source: https://wiki.freecad.org/Std_DockOverlayMouseTransparent | version: 26.3 | category: User_Documentation -->

DockOverlayToggleTransparent DockOverlayToggleLeft Std View Menu

| Std DockOverlayMouseTransparent |
| Menu location |
|---|
| View → Overlay Docked Panel → Bypass Mouse Events in Overlay Panels |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| TT |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Std_DockOverlayAll |
|  |

## Description

The **Std DockOverlayMouseTransparent** command toggles a global "click-through" mode for all panels currently in the overlay system.

When this mode is activated, **all overlay panels become completely non-interactive to mouse input**. All mouse actions —clicks, drags, scrolls, etc.— will pass directly through the panels to the 3D View or whichever widget is underneath them. The panels effectively become a visual-only layer.

The mouse cursor will also change to indicate that this special mode is active.

This mode is designed for situations where a user needs to keep panels visible for reference but wants to perform a series of uninterrupted mouse operations in the 3D View without the risk of accidentally hovering over a panel and making it opaque.

To exit this mode and make the overlay panels interactive again, the command must be invoked again or the Esc key must be pressed.

## Usage

1. The overlay mode must be active.
2. There are several ways to invoke the command:

  - Select the **View → Overlay Docked Panel → Bypass Mouse Events in Overlay Panels** option from the menu.
  - Use the keyboard shortcut: T then T.

3. To disable the mode, use the same command again or press Esc.

## Preferences

This command is a manual toggle that provides a more forceful "click-through" behavior than the automatic settings available in the Preferences Editor. It differs by making the entire panel non-interactive, not just the transparent parts, and it remains active until toggled off.

The related automatic settings can be found at **Edit → Preferences → Display → UI → Overlay**:

- **Automatically pass through of the mouse cursor**: Automatically passes mouse clicks through the transparent areas of an overlay panel.
- **Automatically pass through of the mouse wheel**: Automatically passes mouse wheel events through the transparent areas of an overlay panel.

DockOverlayToggleTransparent DockOverlayToggleLeft Std View Menu Std Base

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
