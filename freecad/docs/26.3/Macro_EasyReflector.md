# Macro EasyReflector
<!-- source: https://wiki.freecad.org/Macro_EasyReflector | version: 26.3 | category: User_Documentation -->

| Macro EasyReflector |
| Description |
|---|
| Easily manage textures with this Feature Python object Macro version: 0.2023.12.09 Last modified: 2023-12-09 FreeCAD version: Python 3 versions Download: ToolBar Icon Author: TheMarkster |
| Author |
|---|
| TheMarkster |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Full Documentation on Github Macros recipes How to install macros |
| Macro Version |
|---|
| 0.2023.12.09 |
| Date last modified |
|---|
| 2023-12-09 |
| FreeCAD Version(s) |
|---|
| Python 3 versions |
| Default shortcut |
|---|
| *None* |
| See also |
|---|
| *None* |
|  |
|---|
|  |

## Description

EasyReflector makes it easy to manage textures in FreeCAD. It creates a Feature Python object that persists when the document is reloaded. Select from a variety of included textures, or use your own images.

Full documentation can be found on github: EasyReflector.

Macro EasyReflector screenshot‎

## Legend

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
    "https://gist.github.com/mwganson/aea3c51981c0b994cfd961cf4db56b50/raw/71b325b7c1568e2460beb099f553225a5516fc44/EasyReflector.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://gist.github.com/mwganson/aea3c51981c0b994cfd961cf4db56b50/raw/71b325b7c1568e2460beb099f553225a5516fc44/EasyReflector.FCMacro")

```
https://gist.github.com/mwganson/aea3c51981c0b994cfd961cf4db56b50/raw/71b325b7c1568e2460beb099f553225a5516fc44/EasyReflector.FCMacro

ToolBar Icon

## Script

**Macro EasyReflector.FCMacro**

EasyReflector.FCMacro
