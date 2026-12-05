# Std LinkMakeGroup
<!-- source: https://wiki.freecad.org/Std_LinkMakeGroup | version: 26.3 | category: User_Documentation -->

Recompute TreeSelectAllInstances Std Base

| Std LinkMakeGroup |
| Menu location |
|---|
| None |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Std Part, Std Group, PartDesign Body |
|  |

## Description

Std LinkMakeGroup creates a specialized container called a LinkGroup. Unlike a Std Group, a LinkGroup has its own coordinate system (Placement) and can manage the lifecycle of its contents through different modes. It is primarily used for organizing assemblies and managing complex object references.

### Historical note

This command was originally envisaged for the Assembly 3 third-party workbench, and it was added to FreeCAD's core in v0.19 as part of the App Link introduction. As such, it predates the introduction of FreeCAD's built-in Assembly Workbench in v1.0. Thus some of Std LinkMakeGroup's features may no longer apply to building assemblies when using the Assembly workbench.

## Usage

### With selection

1. Select one or more objects in the Tree View or 3D View.
2. Right-click on the selection to display the context menu.
3. Navigate to **Link Actions → Link Group** in the context menu.
4. Select one of the options from the menu:

  - **Simple Group**: Creates an empty LinkGroup and moves the selected objects into it as-is. The Data**LinkMode** property is set to `None`.
  - **Group With Links**: Creates a new Link for every selected object and places these links inside the LinkGroup.

    - The original objects remain in their original location in the Tree View.
    - The Data**Placement** of the original objects is copied to the new links so they appear in the same location.
    - The Data**LinkMode** property of the group is set to `Auto Delete`.

  - **Group With Transform Links**: Creates a new Link for every selected object and places them inside the LinkGroup.

    - The original objects remain in their original location in the Tree View.
    - The Data**Placement** the original objects is not copied; all new links are reset to the origin `(0,0,0)`.
    - The Data**LinkMode** property of the group is set to `Auto Delete`.
    - The Data**LinkTransform** property of each created link is set to `True`.

### Without selection

1. Right-click on an empty area, either on the Tree View panel or on the 3D View, to display the context menu.
2. Navigate to **Link Actions → Link Group** in the context menu.
3. Select an option from the menu:

  - **Simple Group**: Creates an empty LinkGroup. The Data**LinkMode** property is set to `None`.
  - **Group With Links**: Creates an empty LinkGroup. The Data**LinkMode** property is set to `Auto Delete`.
  - **Group With Transform Links**: Creates an empty LinkGroup. The Data**LinkMode** property is set to `Auto Delete`.

### Notes

- To add objects to a `LinkGroup` after its creation, drag and drop objects into the group in the Tree View.
- In groups where Data**LinkMode** is set to `Auto Delete`, removing an object from the group or dragging it out of the folder will permanently delete that object from the document.
- When Data**LinkTransform** is `True`, the link's Data**Placement** becomes a read-only indicator (shown in green). To move the link, you must modify the (usually hidden) Data**Link Placement** property.

## Properties

### Data

Link

- Data**Placement** (`Placement`): Standard placement of the LinkGroup. Objects inside the group are positioned relative to this coordinate system. In other words, moving a LinkGroup moves all its contents in the 3D View.
- Data**Link Mode** (`Enumeration`): Controls the automated behavior of the group when objects are added or removed:

  - `None`: The group acts as a simple container. Removing an object from the group does not affect the object's existence in the document.
  - `Auto Delete`: The group assumes ownership of its contents. If an object is removed from the Data**Element List** or dragged out of the group in the Tree View, the object is permanently deleted from the document.
  - `Auto Link`: If a document object is added to the group, the group automatically wraps it in an App Link.
  - `Auto UnLink`: A selective cleanup mode. It distinguishes between objects that the group created automatically (such as "helper links" generated via the `Auto Link` mode) and objects that the user manually moved into the group. It will only delete the objects it created itself; any "guest" objects the user added are preserved when they are removed from the group.

- Data (Hidden)**Element List** (`LinkList`): An internal list of references to the document objects contained within the group.
- Data (Hidden)**Visibility List** (`BoolList`): A boolean list that stores the visibility state of each item in the Data**Element List**. This allows the group to manage the visibility of its contents independently of the objects' own settings. To edit or view this property in the Property

### View

Link

- View**Draw Style** (`Enumeration`)
- View**Line Width** (`FloatConstraint`)
- View**Override Material** (`Bool`): it defaults to `false`; if set to `true` it will override the Data**Linked Object'**s material, and it will display the colors defined in View**Shape Material**.
- View**Point Size** (`FloatConstraint`)
- View**Selectable** (`Bool`)
- View**Shape Material** (`Material`)

## Scripting

TBD.

Recompute TreeSelectAllInstances Std Base Std Base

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
