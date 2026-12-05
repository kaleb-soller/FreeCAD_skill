# Macro HighlightDifference
<!-- source: https://wiki.freecad.org/Macro_HighlightDifference | version: 26.3 | category: User_Documentation -->

| HighlightDifference |
| Description |
|---|
| Compute the difference between two shapes. Additions are marked red, removals are marked green. Both original parts will be half transparent. The volume of the additions and removals are printed in the console. Macro version: 1.0 Last modified: 2015-09-24 Download: ToolBar Icon Author: Gaël Ecorchard |
| Author |
|---|
| Gaël Ecorchard |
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
| 2015-09-24 |
| FreeCAD Version(s) |
|---|
| *None* |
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

Compute the difference between two shapes. Additions are marked red, removals are marked green. Both original parts will be half transparent. The volume of the additions and removals are printed in the console.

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
    "https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightDifference.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightDifference.FCMacro")

```
https://raw.githubusercontent.com/FreeCAD/FreeCAD-macros/master/Utility/HighlightDifference.FCMacro

Result difference two objects created

## Example

- Original objects
- The resulting objects are coloured red and green (here offset)
- The original objects are transparent 80% and not modify

## Script

The code is visible on Github: Utility/HighlightDifference.FCMacro.

## Links

- See for the complementary macro Macro_HighlightCommon
- The discussion on forum "collision detection", overlapping
