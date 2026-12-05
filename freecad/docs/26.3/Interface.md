# Interface
<!-- source: https://wiki.freecad.org/Interface | version: 26.3 | category: User_Documentation -->

## Introduction

The FreeCAD interface is based on Qt, a well known graphical user interface (GUI) toolkit, particularly used in Linux, but also available in Windows and MacOS.

Standard interface in v0.19.

The main window of the application can be roughly divided into 11 sections:

1. The Main View Area, which can contain different tabbed windows
2. The 3D View, normally embedded in the Main View Area
3. The upper part of the Combo View, which includes the Tree View and Task Panel
4. The lower part of the Combo View, which includes the Property View
5. The Selection View
6. The Report View
7. The Python Console
8. The Status Bar
9. The toolbar area, see the following information on the toolbars
10. The Workbench selector, which itself is a toolbar
11. The standard menu

## Components of the interface

Like many pieces of software, FreeCAD includes a standard menu bar, and then a series of toolbars and panels where the user tools are found.

### Menus

The standard menus are: **File**, **Edit**, **View**, **Tools**, **Macro**, **Windows**, **Help**.

### Toolbars

The standard toolbars that appear in the interface are:

- File toolbar: tools to work with files, open documents, copy, paste, undo and redo actions.
- Workbench toolbar: it contains a single widget to select the active workbench.
- Macro toolbar: tools to record, edit, and execute macros.
- View toolbar: tools to control how objects appear in the 3D view.
- Structure toolbar: tools to organize objects in the document, and create links to additional documents.

These can be turned on and off by right clicking on an empty space on one of the toolbars and choosing the desired element, or from the menu, **View → Toolbars**.

### Panels

The main panels that allow working with objects are:

- 3D View: the area where 2D and 3D geometry is drawn.
- Combo View: the panel that contains the Tree View, the Task Panel, and the Property View.
- Tree View: the element that shows all objects in the document and their parametric history.
- Task Panel: the panel that shows different actions and options depending on the drawing tool selected.
- Property View: the place where object properties are modified.
- Selection View: the panel that shows elements that are currently selected.
- Report View: the text box that shows different messages from the application and its tools.
- Python Console: the editor that allows running Python code interactively to see results in the 3D View.
- Status Bar: the bar that shows certain messages from the application, and that has the mouse navigation selector.
- DAG View: an alternative to the Tree View, which shows the relationships between different objects through a graph.

With the exception of the 3D view, all can be turned on and off by right clicking on an empty space on one of the top toolbars and choosing the desired element, or from the menu, **View → Panels**.

To activate and deactivate the Status Bar use the menu, **View → Status Bar**.

### Other

Other useful interfaces and windows include:

- Scene inspector: a panel that shows the Coin3D nodes that make up the scenegraph. For power users and developers, it may be useful to troubleshoot operations that manipulate the scene directly, and the objects created in the 3D View.
- Dependency graph: a window showing the dependency graph of all the objects in the document, created with the auxiliary program Graphviz. It is helpful to recognize problems in the creation of objects, such as circular dependencies, which may not be entirely evident from the Tree View or the DAG View.

### Customization

Toolbars can have more or fewer buttons, and custom toolbars can be created with a mix of different tools, and to store developed macros.

These options are in the menu, **Tools → Customize**. See Interface Customization.

## Dock panel overlay

introduced in 1.0 Dock panel overlay enabled, showing transparent and auto-hidden panels

The dock panel overlay system is a feature to maximize the space available for the 3D View. It transforms standard docked panels, like the Combo View, into floating, transparent widgets that sit on top of the 3D view. This allows the 3D view to expand and use the space the panels previously occupied. The overlay panels become fully opaque and interactive when the mouse hovers over them, and transparent again when the mouse moves away, even enabling clicking through them to interact with the model.

The main switch for this feature is the **Toggle overlay for all** command. Additional commands are available for more granular control.

### Overlay Modes

Each panel in the overlay system can be set to a different mode, allowing for a customized workflow. These settings are available by clicking the overlay mode button () in the title bar of an overlay panel.

- **None**: This is the default mode. The panel remains visible but transparent when not in use, and becomes opaque on mouse-over. It provides a good balance between access to tools and 3D view space.

- **Auto hide**: This mode completely hides the panel by sliding it off-screen. The panel will only reappear when you move your mouse to the edge of the window where it is hiding. This mode provides the maximum screen space and is suitable for panels that are used infrequently.

- **Show on edit**: A context-aware mode that automatically shows the panel when an object's edit mode is entered (e.g., editing a sketch). When the edit is finished, the panel automatically hides again. This mode well suited for the Task Panel, for instance.

- **Hide on edit**: The opposite of "Show on edit". This mode automatically hides the panel when an object's edit mode is entered. This is useful for clearing away secondary panels (like the Report View) to reduce clutter while focusing on a specific task.

- **Auto task**: A smart version of "Show on edit", designed for the Task Panel. It shows the panel only when a command opens an active task, and hides it the moment the task is completed, providing a more automated workflow.

### Commands

The following commands control the dock panel overlay feature:

- **Toggle overlay for all**: The master switch for the overlay feature. Toggles overlay mode on or off for all panels.
- **Toggle transparent for all**: Toggles the special "transparent active" mode, where panels remain transparent even when you mouse over them.
- **Toggle overlay**: Toggles overlay mode for the single panel currently under the mouse cursor.
- **Toggle transparent mode**: Toggles the "transparent active" mode for the single panel currently under the mouse cursor.
- **Toggle left**, **Toggle right**, **Toggle top**, **Toggle bottom**: Show or hide the entire group of overlay panels on a specific side of the screen.

Interface

- Preferences Editor, Interface Customization
- Main window: Standard menu, Main view area, 3D View, Combo view (Tree View, Task Panel, Property View), Selection view, Report View, Python console, Status Bar, DAG View, Workbench Selector
- Auxiliary windows: Scene inspector, Dependency graph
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
