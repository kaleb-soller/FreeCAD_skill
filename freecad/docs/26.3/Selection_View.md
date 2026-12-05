# Selection View
<!-- source: https://wiki.freecad.org/Selection_View | version: 26.3 | category: User_Documentation -->

## Introduction

The Selection View is a panel in the interface by default located below the Combo View. Just like the Property View, it shows more information about the currently selected objects.

A selection can be made by picking an object in the 3D View or in the Tree View. Multiple objects can be selected by holding Ctrl.

Selection View indicated by the number 5, in the standard interface.

## Selection of objects

The Tree View of this example has two PartDesign Bodies, with several features each, and a simple Part Cone. The tree is as follows.

The Selection View is empty if no object is selected in the 3D View or in the Tree View.

If you select an object, it will appear in the list of objects, together with the document it belongs to. Both the read-only internal `Name`, and the user changeable `Label` will be displayed.

The `Name` can contain only basic alphanumeric characters `[_0-9a-zA-Z]`, while the `Label` can contain any symbol including spaces and accented characters.

```
Document#Name (Label)

```

If you select various objects, they will be listed in the view. If these objects are located inside a type of container, for example, a PartDesign Body, the displayed name will be given in a hierarchical manner, that is, `Document#Parent.Child`. In this case, not only the child, but the entire parent will appear highlighted in the 3D View.

```
Document#Body.Feature. (Feature_label)

```

Individual body elements, that is, vertices, edges, and faces, can be selected, and they will be displayed in a hierarchical manner as well.

```
Document#Body.Feature.Vertex (Feature_label)
Document#Body.Feature.Edge (Feature_label)
Document#Body.Feature.Face (Feature_label)

```

## Search bar

If you have many objects in your document and you cannot pick the one that you want from the 3D View or from the Tree View, you can write the partial name of the object in the search field; it will search all names in the document, and show a list of those that partially match the text that you entered. If you find the object that you are looking for, you may click on it to select it.

## Context menu

Right-clicking an element in the list opens a context menu with the following commands:

- **Select Only**: deselects everything, and selects only the parent object that contains the given element.
- **Deselect**: completely removes the selection of all objects.
- **Zoom Fit**: deselect everything, and selects only the parent object that contains the given element. Moreover, the 3D View is panned and zoomed so that the parent object is centered on the screen. This is useful when selecting one object in the Tree View, and then quickly focus the camera on it in the 3D View.
- **Go to Selection**: deselects everything, and selects only the the parent object that contains the selected element. In this case, the Tree View is adjusted and expanded to show exactly where the selected object is in the tree. This is useful when the objects in the 3D View are contained inside many container objects in the Tree View, for example, Std Parts, Std Groups, PartDesign Bodies, Arch BuildingParts, and similar. When you have hundreds of bodies, it is easier to select the object in the 3D View, and then choose **Go to Selection**, to immediately locate the object in the Tree View, and then proceed to edit its properties in the Property View.
- **Mark to Recompute**: marks the selected object as "Touched", meaning that its properties will be updated next time the document is recomputed.
- **To Python Console**: this creates a variable `obj` that holds a reference to the parent object. This is useful when writing scripts and testing commands in the Python console. Instead of using the full name of the object, it's easier to use the shorter and more compact name `obj`. See also Std SendToPythonConsole.

## Picked object

if the **Picked object list** checkbox is checked, a secondary list will appear showing all the sub-elements (vertices, edges, and faces) that could be selected by a single click, even those that are behind (hidden by) other objects.

Interface

- Preferences Editor, Interface Customization
- Main window: Standard menu, Main view area, 3D View, Combo view (Tree View, Task Panel, Property View), Selection view, Report View, Python console, Status Bar, DAG View, Workbench Selector
- Auxiliary windows: Scene inspector, Dependency graph
Std Base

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
