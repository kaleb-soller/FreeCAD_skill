# Selection methods
<!-- source: https://wiki.freecad.org/Selection_methods | version: 26.3 | category: User_Documentation -->

Mouse navigation Navigation Cube Index

## Overview

Selection methods in FreeCAD allow picking objects in the FreeCAD Interface: such as 3D View, Tree View, Selection View, and other dialogs. Some selection methods are workbench specific and are documented in the particular workbench documentation.

## 3D View

There are several methods to select objects in the 3D View. For all methods selection filters are taken into account.

### Simple selection

Simple selection with the mouse (by default left-click) and pre-selection (hover) are described in the mouse navigation page.

### Repeated clicks

1.1 and below

The first click selects a sub-element (vertex, edge or face) of the object under the mouse. A second click selects the whole object.

The third click extends the selection to its container object (PartDesign Body, Std Part, and others). Further clicks expand the selection up the container chain.

### Selection commands

- To select all objects: Std SelectAll.
- To box select multiple whole objects: Std BoxSelection.
- To box select multiple subelements: Std BoxElementSelection or Part BoxSelection (faces only).

### Drag box selection

introduced in 26.3

With common navigation styles, objects can be box selected in the 3D View without using the Std BoxSelection command. You can drag a rectangle from left to right or vice-versa. The selection behavior is the same as with that command.

## Selection View

The Selection View shows the names of the objects being selected, including their full name within an object, for example, `Unnamed#Body.Box001.Face17`.

It also allows to perform some actions like Std ViewFitSelection, and sending the object to the Python Console.

### Object export

*This should be in the Selection View page.*

Select any complex object, for example, a PartDesign Body or Std Part, then in the Selection View select again the object, and then press Ctrl + C in the keyboard to open the **Object selection** dialog. This allows copying the selected object together with all or only some of that object's dependency objects. For example, for a Std Part the possible objects to select include the Std Part itself, but also its Origin, its three base axes (XYZ), and its three base planes (XY, YZ, XZ).

After pressing OK, the selected objects are copied into memory, and then can be pasted in the document to duplicate these objects only.

Object selection dialog that is launched from the Selection View.

## Tree View

In the Tree View items can be selected, or deselected, one at a time, by holding the Ctrl key and clicking with the mouse.

A range of items can be selected by clicking on the first item, holding Shift, and clicking on the last item.

Selecting a single item will also show its properties in the Property View.

Double clicking will open any associated task panel containing actions. Make sure to close this task panel before executing another command or switching to any other workbench.

More methods are available by opening the context menu (right-click), depending on the object selected or the active workbench; see the information in Tree View.

With the vertex, edge and face selection filter options, selecting from the Tree View is not possible.

## Scripting

Selecting objects is inherently a graphical task and therefore it is only available when the graphical user interface is loaded.

These methods can be used in macros or from the Python Console:

```
import FreeCADGui as Gui

Gui.Selection.addSelection
Gui.Selection.addSelectionGate
Gui.Selection.Filter

```

The `addSelectionGate` method prevents the user from selecting objects not specified in the selection string. A  symbol appears when the pointer is over an item not in the specified group.

```
Gui.Selection.addSelectionGate("SELECT Part::Feature SUBELEMENT Edge")

#### or
Gui.Selection.addSelectionGate("SELECT Part::Feature SUBELEMENT Face")

#### or
Gui.Selection.addSelectionGate("SELECT Part::Feature SUBELEMENT Vertex")

```

To remove `SelectionGate()`:

```
Gui.Selection.removeSelectionGate()

```

See the Source documentation and Std PythonHelp for more help on using these tools.

Mouse navigation Navigation Cube Index User documentation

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
