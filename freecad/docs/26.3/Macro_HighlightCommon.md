# Macro HighlightCommon
<!-- source: https://wiki.freecad.org/Macro_HighlightCommon | version: 26.3 | category: User_Documentation -->

| HightlightCommon |
| Description |
|---|
| Highlight common parts by showing the common shape in red and setting half-transparency on original parts (the original objects are not modified) Macro version: 2.3.2 Last modified: 2021-07-01 FreeCAD version: 0.17 and above Download: ToolBar Icon Author: JMG |
| Author |
|---|
| JMG |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Macros recipes How to install macros |
| Macro Version |
|---|
| 2.3.2 |
| Date last modified |
|---|
| 2021-07-01 |
| FreeCAD Version(s) |
|---|
| 0.17 and above |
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

Highlight common parts by showing the common shape in red and setting half-transparency on original parts (the original objects are not modified)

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
    "https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightCommon.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightCommon.FCMacro")

```
https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightCommon.FCMacro

Volume common of objects selected

## Script

ToolBar Icon

**Macro_HighlightCommon.FCMacro**

The code is visible on Github: Utility/HighlightCommon.FCMacro.

## Links

- See for the complementary macro Macro_HighlightDifference
- My blog Linux for an engineer for the code and other interesting macros for FreeCAD
- The discussion on forum "collision detection", overlapping
