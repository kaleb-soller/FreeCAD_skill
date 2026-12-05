# Std DlgMacroExecute
<!-- source: https://wiki.freecad.org/Std_DlgMacroExecute | version: 26.3 | category: User_Documentation -->

DlgMacroRecord DlgMacroExecuteDirect Std Macro Menu

| Std DlgMacroExecute |
| Menu location |
|---|
| Macro → Macros |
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
| Std DlgMacroExecuteDirect |
|  |

## Description

The **Std DlgMacroExecute** command opens the *Execute Macro* dialog box. From this dialog box macros can be executed, edited and managed.

The Execute Macro dialog box

## Usage

1. There are several ways to invoke the command:

  - Press the Macros button.
  - Select the **Macro →  Macros** option from the menu.

2. The **Execute Macro** dialog box opens. See Options.

## Options

### Find file / Find in files

: introduced in 1.0
: These two input boxes can be used to filter macros from the file list on the **User macros** tab or the **System macros** tab. You may use regular expressions or simply enter text. All matches are case-insensitive.
: **Find file** filters the list by filename. Only filenames that match the entered text will appear in the list. **Find in files** filters the list by file content. Only files whose text content matches the entered text will appear in the list.
: Remove all text from a filter's input box to disable it. If both input boxes contain text, both filters are applied. Filtering may result in an empty list.

### User macros

: The **User macros** tab lists the macros available in the **User macros location**.

1. Click a macro in the list to select it.
2. The name of the selected macro will appear in the **Macro Name** box.

### System macros

: To make use of the **System macros** tab you must create a folder named Macro as a sibling folder of the bin folder where FreeCAD is installed and put some macros there.
: To find the bin folder enter this in the Python Console:
:

```
App.getHomePath()

```

1. Click a macro in the list to select it.
2. The name of the selected macro will appear in the **Macro Name** box.

### User Macros Location

1. Press the … button to change the user macros location.
2. Browse to a different folder and select it.

### Execute

1. To execute a macro do one of the following:

  - Select the macro in the list and press the Execute button.
  - Double-click the macro in the list.

2. The dialog box closes.
3. The macro is executed.

### Close

1. Press Esc or the Close button to close the dialog box.

### Create

1. Press the Create button to create a new macro file.
2. Enter a name in the dialog box that pops up. You do not have to include the .FCMacro extension.
3. Press Enter or the OK button.
4. Both dialog boxes close.
5. The new file is opened in the Macro Editor.

### Delete

1. Select the macro you want to delete in the list.
2. Press the Delete button.
3. Press the Yes button in the confirmation dialog box that pops up.

### Edit

1. Select the macro you want to edit in the list.
2. Press the Edit button.
3. The dialog box closes.
4. The selected file is opened in the Macro Editor.

### Rename

1. Select the macro you want to rename in the list.
2. Press the Rename button.
3. Enter a new name in the dialog box that pops up. You do not have to include the .FCMacro extension.
4. Press Enter or the OK button.

### Duplicate

1. Select the macro you want to duplicate in the list.
2. Press the Duplicate button.
3. Enter a new name in the dialog box that pops up. You do not have to include the .FCMacro extension.
4. Press Enter or the OK button.

### Toolbar

1. Select the macro you want to add to a custom toolbar in the list.
2. Press the Toolbar button.
3. Two 'walkthrough' dialogs will guide you through the required steps. See Interface Customization for more information.

### Download

1. Press the Download button to start the Addon Manager.

## Notes

- To learn more about macros see the Macros page.

## Preferences

See also: Preferences Editor.

- The user macros location can also be changed in the preferences: **Edit → Preferences → Python → Macro → Macro Path**.

DlgMacroRecord DlgMacroExecuteDirect Std Macro Menu Std Base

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
