# Macro GMSH
<!-- source: https://wiki.freecad.org/Macro_GMSH | version: 26.3 | category: User_Documentation -->

| GMSH Macro |
| Description |
|---|
| Create FEM Meshes by GMSH Mesh Generator. It is possible to create linear or bilinear (quadratic) like Beam, Shell and Volume elements. Macro version: 1.0 Last modified: 2015-08-24 FreeCAD version: All Download: ToolBar Icon Author: psicofil |
| Author |
|---|
| psicofil |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Macros recipes How to install macros |
| Macro Version |
|---|
| 1.0 |
| Date last modified |
|---|
| 2015-08-24 |
| FreeCAD Version(s) |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| See also |
|---|
| FEM Mesh from shape by Gmsh |
|  |
|---|
|  |

## Important information

This macro is outdated. It is Python 2.x code. All the code has been directly integrated in the FEM Workbench before FreeCAD Version 0.20. See FEM MeshGmshFromShape.

## Description

Simple macro to create FEM Meshes by the Mesh Generator GMSH. It is possible to create linear or bilinear (quadratic) like Beam, Shell and Volume elements.

Temporary code for external macro link. Do not use this code. This code is used exclusively by Addon Manager. *Link for optional manual installation: Macro*

```

# This code is copied instead of the original macro code
# to guide the user to the online download page.
# Use it if the code of the macro is larger than 64 KB and cannot be included in the wiki
# or if the RAW code URL is somewhere else in the wiki.

from PySide import QtGui, QtCore

diag = QtGui.QMessageBox(QtGui.QMessageBox.Information,
    "Information",
    "This macro must be downloaded from this link\n"
    "\n"
    "https://raw.githubusercontent.com/psicofil/Macros_FreeCAD/master/Macros/GMSHMesh.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://raw.githubusercontent.com/psicofil/Macros_FreeCAD/master/Macros/GMSHMesh.FCMacro")

```
https://raw.githubusercontent.com/psicofil/Macros_FreeCAD/master/Macros/GMSHMesh.FCMacro

## Script

The macro you can find in the following github repository: GMSH Macro

ToolBar Icon

**GMSHMesh.FCMacro GMSH Macro.FCMacro**

## Additional Installations

GMSH has to be installed. See gmsh.info. The macro is intended to run on Linux, OSX and Windows operating system. The binary path of GMSH has to be adapted in the macro.

## Links

The page discussion GMSH macro

See the how to use the macro on YouTube.
