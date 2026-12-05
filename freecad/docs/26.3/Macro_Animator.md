# Macro Animator
<!-- source: https://wiki.freecad.org/Macro_Animator | version: 26.3 | category: User_Documentation -->

| Macro Animator |
| Description |
|---|
| Animate your model by animating its properties with this feature Python object Macro version: 0.2026.09.09 Last modified: 2026-09-09 FreeCAD version: Python 3 versions Download: ToolBar Icon Author: TheMarkster |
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
| 0.2026.09.09 |
| Date last modified |
|---|
| 2026-09-09 |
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

Animator makes it very easy to animate your models by animating various properties. Available supported properties are kept in a drop down list for your convenience. Select the property to animate and double click the Animator object to start the animation. Double click again to stop the animation or let it complete. By default 100 frames are used with the start value of the property = 0 and the step increment of 1.0 per iteration through the loop. All of this easily configurable from the property view.

Performance tip: if only placement properties are getting modified during animation, often creating a Draft Clone of the object and translating the clone is much faster.

Full documentation can be found on github: Animator.

Macro Animator screenshot‎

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
    "https://gist.github.com/mwganson/dace9e8dcfd861500647f9405c668358/raw/9d8ad126f26c94627f62daac3af3774d4c202ded/Animator.py" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://gist.github.com/mwganson/dace9e8dcfd861500647f9405c668358/raw/9d8ad126f26c94627f62daac3af3774d4c202ded/Animator.py")

```
https://gist.github.com/mwganson/dace9e8dcfd861500647f9405c668358/raw/9d8ad126f26c94627f62daac3af3774d4c202ded/Animator.py

ToolBar Icon

## Script

**Macro Animator.py**

Animator.py
