# Macro Honeycomb
<!-- source: https://wiki.freecad.org/Macro_Honeycomb | version: 26.3 | category: User_Documentation -->

| Macro Honeycomb |
| Description |
|---|
| Create a fully parametric feature Python Honeycomb object, compatible in and outside of Part Design Macro version: 0.2024.08.27 FreeCAD version: Python 3 versions Download: ToolBar Icon Author: TheMarkster |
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
| 0.2024.08.27 |
| Date last modified |
|---|
|  |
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

Macro Honeycomb creates a fully parametric Honeycomb object that is compatible inside and outside of Part Design workbench. The honeycomb grid includes an optional border and can be either oval-shaped (elliptical) or rectangular. It is an update for and eventual replacement of Macro FCHoneycombMaker, which does not produce a feature Python object, but rather relies on a spreadsheet and some Draft arrays.

Full documentation can be found on github: Honeycomb.

Macro Honeycomb screenshot‎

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
    "https://gist.github.com/mwganson/97d185ac2114701b26d3da47dccc9f7a/raw/46b27ad36991a460e9772ddb5e73b3115a1329be/Honeycomb.py" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://gist.github.com/mwganson/97d185ac2114701b26d3da47dccc9f7a/raw/46b27ad36991a460e9772ddb5e73b3115a1329be/Honeycomb.py")

```
https://gist.github.com/mwganson/97d185ac2114701b26d3da47dccc9f7a/raw/46b27ad36991a460e9772ddb5e73b3115a1329be/Honeycomb.py

ToolBar Icon

## Script

**Macro Honeycomb.py**

Honeycomb.py
