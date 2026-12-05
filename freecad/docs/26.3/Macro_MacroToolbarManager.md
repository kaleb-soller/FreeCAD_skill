# Macro MacroToolbarManager
<!-- source: https://wiki.freecad.org/Macro_MacroToolbarManager | version: 26.3 | category: User_Documentation -->

| Macro MacroToolbarManager |
| Description |
|---|
| Easily manage custom macro toolbars Macro version: 0.2026.08.28 Last modified: 2026-08-28 FreeCAD version: Python 3 versions Download: ToolBar Icon Author: TheMarkster |
| Author |
|---|
| TheMarkster |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Full Documentation on GithubForum discussion page Macros recipes How to install macros |
| Macro Version |
|---|
| 0.2026.08.28 |
| Date last modified |
|---|
| 2026-08-28 |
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

MacroToolbarManager makes it easy to edit custom macro toolbars.

Full documentation can be found on github: MacroToolbarManager. Note: latest version requires recent version of FreeCAD. If it doesn't work, try the 2023.10.27 version available at the above github link.

Forum discussion page for this macro: Forum

Macro MacroToolbarManager screenshot‎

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
    "https://gist.github.com/mwganson/3464e2d54e859ee94ec8d7ce20c75660/raw/2662329af7a0ce1e8d3be5a8f3859050d58daf37/MacroToolbarManager.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://gist.github.com/mwganson/3464e2d54e859ee94ec8d7ce20c75660/raw/2662329af7a0ce1e8d3be5a8f3859050d58daf37/MacroToolbarManager.FCMacro")

```
https://gist.github.com/mwganson/3464e2d54e859ee94ec8d7ce20c75660/raw/2662329af7a0ce1e8d3be5a8f3859050d58daf37/MacroToolbarManager.FCMacro

ToolBar Icon

## Script

**Macro MacroToolbarManager.FCMacro**

MacroToolbarManager.FCMacro
