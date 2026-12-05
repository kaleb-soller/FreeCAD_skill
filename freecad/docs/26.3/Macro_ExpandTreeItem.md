# Macro ExpandTreeItem
<!-- source: https://wiki.freecad.org/Macro_ExpandTreeItem | version: 26.3 | category: User_Documentation -->

| Macro ExpandTreeItem |
| Description |
|---|
| This macro expands selected tree and all sub trees in the tree view. If there is no selection, all trees are expanded. Macro version: 00.02 Last modified: 2019-07-25 FreeCAD version: All Download: ToolBar Icon Author: wmayer, UR_ |
| Author |
|---|
| wmayer, UR_ |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Macros recipes How to install macros |
| Macro Version |
|---|
| 00.02 |
| Date last modified |
|---|
| 2019-07-25 |
| FreeCAD Version(s) |
|---|
| All |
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

Expands selected tree and all sub trees in the tree view.

if selected tree is already expanded, this tree and all sub trees are collapsed.

if there is no selection, all trees are expanded.

## Usage

Copy the macro in your macro directory, create your tool bar and launch.

## Script

ToolBar Icon .PNG  and the .SVG

**Macro_ExpandTreeItem.FCMacro**

```
# -*- coding: utf-8 -*-
#
# Expands selected tree and all sub trees in the tree view.
# if selected tree is already expanded this tree and all sub trees are collapsed True/False
# if there is no selection all trees are expanded
#
__Title__    = "Macro ExpandTreeItem"
__Author__   = "wmayer, UR_"
__Version__  = "00.02"
__Date__     = "2019-07-25"

import PySide
from PySide import QtGui ,QtCore
from PySide.QtGui import *
from PySide.QtCore import *

def toggleAll(tree, item, collapse):
    if collapse == False:
        tree.expandItem(item)
    elif collapse == True:
        tree.collapseItem(item)

    for i in range(item.childCount()):
        toggleAll(tree, item.child(i), collapse)

mw = Gui.getMainWindow()
trees = mw.findChildren(QtGui.QTreeWidget)

for tree in trees:
    items = tree.selectedItems()

    try:
        if items == []:
            #tree.selectAll()                          # select all object
            for obj in FreeCAD.ActiveDocument.Objects: # select obj.OutList
                if len(obj.OutList) != 0:
                    Gui.Selection.addSelection(obj)
                    items = tree.selectedItems()
            for item in items:
                toggleAll(tree, item, False)
    except Exception:
        None

    for item in items:
            if item.isExpanded() == True:
                toggleAll(tree, item, True)
        #            print ("collapsing")
            else:
                toggleAll(tree, item, False)
        #            print ("expanding")
```

## Link

Objektbaum mit einem Klick komplett aufklappen?
