# Installing more workbenches
<!-- source: https://wiki.freecad.org/Installing_more_workbenches | version: 26.3 | category: Poweruser_Documentation -->

## Introduction

Since v0.17 it is easy to add external workbenches by using the Addon Manager. A regular user doesn't need to do more than use this tool.

Keep reading for more information regarding installation of workbenches.

## General description

Workbenches are nothing more than collections of files that are placed in a folder. This folder is usually compressed into a zip archive. On installation, this folder is simply uncompressed and copied to

```
$ROOT_DIR/Mod/

```

where `$ROOT_DIR` is a top level directory searched by FreeCAD on startup. This is essentially what the Addon Manager does.

The `Mod/` directories are scanned every time FreeCAD is started, and the available workbenches are automatically added.

## Installing system-wide

Workbenches installed in this way will be available to all users. Depending on your system, you might need administrator privileges to access the installation directory.

Copy the workbench folder into `$INSTALL_DIR/Mod/`, where `$INSTALL_DIR` is the FreeCAD installation directory.

- On Linux it is usually `/usr/share/freecad/Mod/`

  - For snap versions (for instance on Ubuntu) it is `$HOME/snap/freecad/common/Mod/`

- On Windows it is usually `C:\Program Files\FreeCAD\Mod\`
- On macOS it is usually `/Applications/FreeCAD/Mod/`

## Installing for a single user

Workbenches installed in this way will be available only to one user, but will not require any administrator privileges.

Copy the workbench folder into `$USER_DIR/Mod/`, where `$USER_DIR` is the FreeCAD directory for a particular `username` (you can find the latter by typing `App.getUserAppDataDir()` in the Python console).

- On Linux it is usually `/home/username/.local/share/FreeCAD/Mod/`
- On Windows it is `%APPDATA%\FreeCAD\Mod\`, which is usually `C:\Users\username\Appdata\Roaming\FreeCAD\Mod\`
- On macOS it is usually `/Users/username/Library/Application Support/FreeCAD/Mod/`.

## Additional information

Additional information on how to create a custom workbench can be found in the Power users hub and the Developer hub.

See also a detailed description in the page how to install additional workbenches.

Power user documentation

- **FreeCAD scripting:** Python, Introduction to Python, Python scripting tutorial, FreeCAD Scripting Basics

---

- **Modules:** Builtin modules, Units, Quantity
- **Workbenches:** Workbench creation, Gui Commands, Commands, Installing more workbenches
- **Meshes and Parts:** Mesh Scripting, Topological data scripting, Mesh to Part, PythonOCC

---

- **Parametric objects:** Scripted objects, Viewproviders (Custom icon in tree view)
- **Scenegraph:** Coin (Inventor) scenegraph, Pivy
- **Graphical interface:** Interface creation, Interface creation completely in Python (1, 2, 3, 4, 5), PySide, PySide examples beginner, intermediate, advanced
- **Macros:** Macros, How to install macros
- **Embedding:** Embedding FreeCAD, Embedding FreeCADGui

---

- **Other:** Expressions, Code snippets, Line drawing function, FreeCAD vector math library (deprecated)

---

- **Hubs:** User hub, Power users hub, Developer hub
