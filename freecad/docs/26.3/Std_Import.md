# Std Import
<!-- source: https://wiki.freecad.org/Std_Import | version: 26.3 | category: User_Documentation -->

Revert Export Std File Menu

| Std Import |
| Menu location |
|---|
| File → Import… |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| Ctrl+Shift+I |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Std Open, Import Export, Import Export Preferences |
|  |

## Description

The **Std Import** command imports geometry from a different file format into the active document. Many file formats are supported and for some formats multiple import options exist. See Import Export for more information.

If an image format is selected the command will create an Image Plane.

## Usage

1. There are several ways to invoke the command:

  - Select the **File →  Import…** option from the menu.
  - Use the keyboard shortcut: Ctrl+I. 1.0 and below
  - Use the keyboard shortcut: Ctrl+Shift+I. introduced in 1.1

2. Optionally select the correct file format in the dialog box.
3. Select a file.
4. Press the Open button.

## Options

- Press Esc or the Cancel button to abort the command.

## Notes

- To convert an imported mesh object into a solid see the Import from STL or OBJ tutorial.
- To import into a new document you can use the Std Open command.
- Some workbenches have additional import commands. See Import Export.

## Preferences

- See Import Export Preferences.

## Image Plane

An Image Plane is a planar representation of an image in the 3D View. It can for example be used when creating a model based on photographs of an existing object.

By default an Image Plane is placed on the global XY-plane. The initial size of an Image Plane is calculated using a 96px/inch resolution.

### Edit

1. To edit an Image Plane do one of the following:

  - Double-click the Image Plane in the Tree View.
  - Right-click the Image Plane in the Tree View and select ** Change Image** from the context menu.

2. If the Image Plane is not plane-parallel to the XY-, XZ- or YZ-plane of the global coordinate system, it is realigned to be plane-parallel to the XY-plane.
3. The **Image plane settings** task panel opens.
4. Optionally select the **XY-plane**, **XZ-plane** or **YZ-plane** of the global coordinate system.
5. Check **Reverse direction** to rotate the Image Plane 180°. The rotation axis depends on the selected plane. For the XY-plane it is the global X-axis. For the XZ and YZ-plane it is the global Z-axis.
6. The **Offset**, **X distance** and **Y distance** are relative to the coordinate system of the Image Plane. A small negative offset can be useful when tracing the image with a sketch or Draft geometry.
7. Optionally change the **Transparency**.
8. **Image Size** options:

  - Scale by numerical input:

    1. Optionally uncheck **Keep aspect ratio** for unequal scaling.
    2. Enter a **Width** and/or **Height**.

  - Scale by picking points:

    1. Press the Calibrate button.
    2. Optionally check **Rotate to align** to rotate the Image Plane so the calibration line becomes aligned to the nearest 45° angle (horizontal, vertical, or diagonal), or **Center on midpoint** to move the Image Plane so the midpoint of the calibration line coincides with the origin of the Image Plane. introduced in 26.3
    3. Pick the first point inside the image. Input hints for the available shortcuts are shown at this stage. introduced in 26.3
    4. Pick the second point inside the image. Hold Ctrl while picking to snap the line to 5° angle increments. introduced in 26.3
    5. A dimension line is displayed.
    6. Enter the desired dimension.
    7. Press Enter or the Apply button.

While calibrating, the keyboard shortcuts R and C toggle the **Rotate to align** and **Center on midpoint** options respectively. introduced in 26.3

### Properties

See also: Property View.

An Image Plane object is derived from an App GeoFeature object and inherits all its properties. It also has the following additional properties:

#### Data

Image Plane

- Data**Image File** (`FileIncluded`): The image file used for the Image Plane. This file is stored in the .FCStd file.
- Data**XSize** (`Length`): The width of the Image Plane.
- Data**YSize** (`Length`): The height of the Image Plane.

#### View

Object Style

- View**Lighting** (`Enumeration`): How the Image Plane is illuminated in the 3D View. Can be `Two side` or `One side`.

Revert Export Std File Menu Std Base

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
