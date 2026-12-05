# Std AddonMgr
<!-- source: https://wiki.freecad.org/Std_AddonMgr | version: 26.3 | category: User_Documentation -->

Measure Std Tools Menu

| Std AddonMgr |
| Menu location |
|---|
| Tools → Addon Manager |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| Addons, Macros |
|  |

## Description

The **Std AddonMgr** command opens the Addon Manager. With the Addon Manager you can install and manage external workbenches, macros, and preference packs provided by the FreeCAD community. By default the available addons are taken from two repositories, FreeCAD-addons and from the Macros recipes page of this wiki. If git is installed on your system, additional macros will be loaded from FreeCAD-macros. Custom repositories can be added in the Addon Manager preferences.

As of May 2025, the Addon Manager can now be used to install and update a self-updating version of itself by installing the "Addon Manager" addon. It is compatible with FreeCAD 0.21 and later.

## Usage

1. Select the **Tools →  Addon Manager** option from the menu.
2. If you are using the Addon Manager for the first time, a dialog box will open warning you that no guarantees can be made regarding the safety or functionality of the addons. Press the Continue button to confirm.
3. The Addon Manager dialog box opens. For more information see Options.
4. If you have installed or updated a workbench a new dialog box will open informing you that you have to restart FreeCAD for the changes to take effect.

## Options

1. The Addon Manager provides two view layouts: "Condensed" and "Expanded". In "Condensed" view, each addon takes a single line, and its description is truncated to fit the available space. "Expanded" shows additional details, including more of the description text as well as maintainer information, more installation details, etc.
2. Five types of addons are supported: workbenches, macros, preference packs, bundles, and "other". You can choose to show just one type, or all of them in a single list.
3. The list can be limited to show just installed packages, just packages with available updates, or just packages that are not yet installed.
4. The list can be filtered, searching for a keyword in the title, description, and tags (description and tags must be specified by the addon developer in their addon's metadata). The filter can even be a regular expression, for fine-grained control of the exact search term.
5. The expanded view shows available version information, description, maintainer information, and installation version information, for packages that provide a package metadata file (or for macros with embedded metadata).
6. Addon data is cached locally, with a variable cache update frequency set in the user preferences.
7. At any time you can choose to manually update your local cache to see the latest updates available for each addon.
8. Update checks may be set up to be automatic, or done manually via a button click (configured in user preferences). If GitPython and git are installed on your system then update information is fetched using git. If not, then update information is obtained from any present metadata file.

Clicking on an addon in this view brings up the addon's Details page:

The details page shows buttons allowing installing, uninstalling, updating, and temporarily disabling an addon. For installed addons it lists the currently installed version and the installation date, and whether that is the most recent version available. Below is an embedded web browser window showing the addon's README page (for workbenches and preference packs), or Wiki page (for macros).

## Preferences

The preferences for the Addon Manager can be found in the Preferences Editor.

## Sorting by score

introduced in 1.0

The Addon Manager supports sorting by a number of different criteria. Most of these are downloaded directly from FreeCAD's servers (which caches them from GitHub and the FreeCAD Wiki) but one, "Score," is not provided by FreeCAD at all, and only appears as an option if the Score Source URL setting is provided in the Preferences.

The Score Source URL is a path to a remote JSON-formatted document listing addons and a "score" of some kind. Score can be calculated in any way the data provider likes, but should be an integer value, with higher scores being "better" in some sense. Any addon not listed is assigned a score of zero internally. The format of the file is a single JSON dictionary where the key is the addon URL (for workbenches and preference packs) or the name of the macro (for macros). See this data source for an example (note the score there is simply the length of the addon's description, and is intended only for testing and demonstration purposes).

## Notes

- The use of addons is not restricted to the FreeCAD version they were installed from. You will also be able to use them in any other FreeCAD version, supported by the addon, that you may have on your system.
- The addons available in the Addon Manager are not part of the official FreeCAD program and are not supported by the core FreeCAD development team. You should read the provided information carefully to make sure you know what you are installing.
- Bug reports and feature requests should be made directly to the creator of the addon by visiting the indicated website. Many addon developers are regular users of the FreeCAD forum, and can also be contacted there.
- If the the source-code management software `git` is installed on your computer the Addon Manager will use it, making updates faster.
- You can also install addons manually. See How to install additional workbenches and How to install macros.

## Information for addon developers

See Addon.

## Scripting

introduced in 0.21

Some features of the Addon Manager are designed for access via FreeCAD's Python API. In particular an addon can be installed, updated, and removed via the Python interface. Most uses of this API require you to create an object with at least three attributes: `name`, `branch` and `url`. For example:

```
class MyAddonClass:
    def __init__(self):
        self.name = "TestAddon"
        self.url = "https://github.com/Me/MyTestAddon"
        self.branch = "main"
my_addon = MyAddonClass()

```

Your object `my_addon` is now ready for use with the Addon Manager API.

### Commandline (non-GUI) use

If your code needs to install or update an addon synchronously (e.g. without a GUI) the code can be very simple:

```
from addonmanager_installer import AddonInstaller
installer = AddonInstaller(my_addon)
installer.run()

```

Note that this code blocks until complete, so you shouldn't run it on the main GUI thread. To the Addon Manager, "install" and "update" are the same call: if this addon is already installed, and git is available, it will be updated via "git pull". If it is not installed, or was installed via a non-git installation method, it is downloaded from scratch (using git if available).

To uninstall, use:

```
from addonmanager_uninstaller import AddonUninstaller
uninstaller = AddonUninstaller(my_addon)
uninstaller.run()

```

### GUI use

If you plan on your code running in a GUI, or supporting running in the full version of FreeCAD, it's best to run your installation in a separate non-GUI thread, so the GUI remains responsive. To do this, first check to see if the GUI is running, and if it is, spawn a `QThread` (don't try to spawn a `QThread` if the GUI is not up: they require an active event loop to function).

```
from PySide import QtCore
from addonmanager_installer import AddonInstaller

worker_thread = QtCore.QThread()
installer = AddonInstaller(my_addon)
installer.moveToThread(worker_thread)
installer.success.connect(installation_succeeded)
installer.failure.connect(installation_failed)
installer.finished.connect(worker_thread.quit)
worker_thread.started.connect(installer.run)
worker_thread.start() # Returns immediately

```

Then define the functions `installation_succeeded` and `installation_failed` to be run in each case. For uninstallation you can use the same technique, though it is usually much faster and will not block the GUI for very long, so in general it's safe to use the uninstaller directly, as shown above.

Measure Std Tools Menu Std Base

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
