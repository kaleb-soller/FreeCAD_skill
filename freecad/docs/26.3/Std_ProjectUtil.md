# Std ProjectUtil
<!-- source: https://wiki.freecad.org/Std_ProjectUtil | version: 26.3 | category: User_Documentation -->

ExportDependencyGraph DlgParameter Std Tools Menu

| Std ProjectUtil |
| Menu location |
|---|
| Tools → Document Utility |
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
| *None* |
|  |

## Description

With the **Std ProjectUtil** command you can extract files from a FreeCAD document (*.FCStd), which is in fact a ZIP file, and, after manual edits, create a new document from them.

The Document Utility dialog box

## Usage

### Extract Document

1. Select the **Tools →  Document Utility** option from the menu.
2. The **Document Utility** dialog box opens.
3. Press the … button to the right of **Extract Document → Source**.
4. Select the *.FCStd file you want to edit.
5. Press the … button to the right of **Extract Document → Destination**.
6. Select a folder where the document should be extracted. It is advisable to select an empty folder.
7. Press the Extract button.
8. Press the Close button to close the dialog box.

### Manual edits

It is important to realize that the files inside a FreeCAD document are interlinked. Only editing a single file will typically lead to errors. To make consistent edits across multiple files use a good code editor, such as Notepad++ (for Windows), Notepadqq (for Linux) or VSCodium (for Mac and others).

### Create Document

1. Select the **Tools →  Document Utility** option from the menu.
2. The **Document Utility** dialog box opens.
3. Press the … button to the right of **Create Document → Source**.
4. Select the Document.xml file. The command will be automatically find all linked files.
5. Press the … button to the right of **Create Document → Destination**.
6. Select a folder where the new document should be created.
7. Press the Create button.
8. A new document with a fixed name, project.fcstd, is created in the selected folder. There is no warning if a file with that name already exists.
9. Optionally check the **Load document file after creation** checkbox.
10. Press the Close button to close the dialog box.

## Notes

- For more information about the FreeCAD document file format see File Format FCStd.

ExportDependencyGraph DlgParameter Std Tools Menu Std Base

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
