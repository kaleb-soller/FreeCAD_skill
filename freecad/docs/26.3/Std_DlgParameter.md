# Std DlgParameter
<!-- source: https://wiki.freecad.org/Std_DlgParameter | version: 26.3 | category: User_Documentation -->

ProjectUtil DlgCustomize Std Tools Menu

| Std DlgParameter |
| Menu location |
|---|
| Tools → Edit Parameters |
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
| Preferences Editor |
|  |

## Description

The **Std DlgParameter** command opens the Parameter Editor. In the Parameter Editor the parameters that control the behavior of FreeCAD and its workbenches can be inspected and optionally removed, added or changed. The parameters are stored in a file called user.cfg, the location of this file depends on your OS.

Working with the Parameter Editor requires some experience. For the most common parameters the Preferences Editor should be used instead.

The Parameter Editor dialog box

## Usage

1. Select the **Tools →  Edit Parameters** option from the menu.
2. The **Parameter Editor** dialog box opens. For more information see Options.
3. Optionally press the Save to disk button to immediately update the user.cfg file. This is not required as FreeCAD will automatically update that file when the application closes.
4. Press the Close button to close the dialog box and finish the command.

## Options

### Left panel

The left panel shows a tree with parameter groups and sub-groups.

The following options are available in the panel's context menu:

#### Expand/Collapse

1. If a selected group has one or more sub-groups it can be expanded or collapsed by choosing this option from the context menu. But you can also expand and collapse the tree in the usual manner.

#### Add Sub-Group

1. Select a group.
2. Select the **Add Sub-Group** option from the context menu.
3. Enter a name for the new sub-group in the dialog box that opens.
4. Press the OK button.

#### Remove Group

1. Select a group.
2. Select the **Remove Group** option from the context menu.
3. Press the Yes button in the dialog box that opens to confirm you want to remove the group (including all its sub-groups, and all parameters in the group and its sub-groups).

#### Rename Group

1. Select a group.
2. Select the **Rename Group** option from the context menu.
3. Enter a new name.
4. A group can also be renamed by double-clicking it.

#### Export Parameter

1. Select a group.
2. Select the **Export Parameter** option from the context menu.
3. Enter a filename in the dialog box.
4. Press the Save button.

#### Import Parameter

1. Select a group that does not contain any sub-groups or remove them first. Any existing parameters in the group will be lost.
2. Select the **Import Parameter** option from the context menu.
3. Select an *.FCParam file in the dialog box.
4. Press the Open button.

### Right panel

The right panel shows the parameters in the group selected in the left panel. If this group only contains sub-groups the right panel will be empty.

The following options are available in the panel's context menu:

#### Change Value

1. Select a parameter.
2. Select the **Change Value** option from the context menu.
3. Enter a new value in the dialog box that opens.
4. Press the OK button.
5. A parameter's value can also be changed by double-clicking its 'Type' or 'Value' field.

#### Remove Key

1. Select a parameter.
2. Select the **Remove Key** option from the context menu.

#### Rename Key

1. Select a parameter.
2. Select the **Rename Key** option from the context menu.
3. Enter a new name.
4. A parameter can also be renamed by double-clicking its 'Name' field.

#### New String Item

1. Select the **New String Item** or **New → New String Item** option from the context menu.
2. Enter a name in the dialog box that opens.
3. Press the OK button.
4. Enter a value in the next dialog box.
5. Press the OK button.

#### New Float Item

1. Select the **New Float Item** or **New → New Float Item** option from the context menu.
2. The next steps are similar to those for a New String Item

#### New Integer Item

1. Select the **New Integer Item** or **New → New Integer Item** option from the context menu.
2. The next steps are similar to those for a New String Item

#### New Unsigned Item

1. Select the **New Unsigned Item** or **New → New Unsigned Item** option from the context menu.
2. The next steps are similar to those for a New String Item

#### New Boolean Item

1. Select the **New Boolean Item** or **New → New Boolean Item** option from the context menu.
2. The next steps are similar to those for a New String Item

### Sorting

By default the groups in each tree level in the left panel are sorted alphabetically, and the parameters in the right panel are sorted alphabetically as well. But the order in each panel can be reversed by clicking the 'Group' or 'Name' header respectively.

### Search

Typing a (partial) string in this input box will fully expand the tree in the left panel and highlight all groups with names that match the entered value. If no matches are found the background of the input box will turn red.

### Find

1. In the left panel select the group where you want to start your search. The search direction is down. The search is not restricted to the group and its sub-groups, but rather the selected group and everything below it in the tree will be searched.
2. Press the Find button.
3. Enter a string in the **Find What** input box. The search is case-insensitive.
4. Check one or more of the **Groups**, **Names** and **Values** checkboxes. Note that only string values will be searched.
5. Optionally (un)check the **Match exact string** checkbox.
6. Press the Find Next button to select the first group with a match. Matching parameters are not individually highlighted. Optionally repeat this until no further matches are found.
7. It is possible to start a new search without closing the dialog box. Again selecting the group from which to start searching is then usually required.
8. Use the Cancel button to close the dialog box.

## Notes

- The Fine-tuning page lists a number of parameters that may be of interest.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

Preferences can be accessed from Python scripts using their corresponding path in the Parameter Editor.

For example, the **Edit → Preferences → Import-Export → DXF → Import Settings → Join geometry** preference appears in **Tools → Edit parameters → BaseApp → Preferences → Mod → Draft → dxfCreatePart** and has type `Boolean`.

It can therefore be accessed in Python using the following code:

```
# get:
App.ParamGet("User parameter:BaseApp/Preferences/Mod/Draft").GetBool("dxfCreatePart")
# set:
App.ParamGet("User parameter:BaseApp/Preferences/Mod/Draft").SetBool("dxfCreatePart", True)

```

ProjectUtil DlgCustomize Std Tools Menu Std Base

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
