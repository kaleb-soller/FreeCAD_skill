# FeaturePython methods
<!-- source: https://wiki.freecad.org/FeaturePython_methods | version: 26.3 | category: Poweruser_Documentation -->

## Introduction

This page serves as a reference for the available overridable methods on Create a FeaturePython object part I or Scripted objects.

## Primary reference

The below methods account for ~99% of the use-cases power-users may have for Python proxy classes.

| `execute(self, obj)` | Called during document recomputes | Do not call `recompute()` from this method (or any method called from `execute()`) as this causes a nested recompute. |
| `onBeforeChange(self, obj, prop)` | Called before a property value is changed | `prop` is the name of the property to be changed, not the property object itself. Property changes cannot be cancelled. Previous / next property values are not simultaneously available for comparison. |
| `onChanged(self, obj, prop)` | Called after a property is changed | `prop` is the name of the property to be changed, not the property object itself. |
| `onDocumentRestored(self, obj)` | Called after a document is restored or a FeaturePython object is copied. | Occasionally, references to the FeaturePython object from the class, or the class from the FeaturePython object may be broken, as the class `__init__()` method is not called when the object is reconstructed. Adding `self.Object = obj` or `obj.Proxy = self` often solves these issues. |

It is not uncommon to encounter a situation where the Python callbacks are not being triggered as they should. Beginners in this area can rest assured that the FeaturePython callback system is not fragile or broken. Invariably when callbacks fail to run it is because a reference is lost or undefined in the underlying code. If, however, callbacks appear to be breaking with no explanation, providing object/proxy references in the `onDocumentRestored()` callback (as noted in the first table above) may alleviate these problems. Until you are comfortable with the callback system, it may be useful to add print statements in each callback to print messages to the console during development.

## Additional methods

The below methods are for **advanced** usage of Python proxy classes and you won't have a need for them most of the time.

- mustExecute
- getViewProviderName
- getSubObject
- getSubObjects
- getLinkedObject
- hasChildElement
- isElementVisible
- canLinkProperties
- allowDuplicateLabel
- redirectSubName
- canLoadPartial
- onBeforeChangeLabel

## Determining available Python methods

Within the FeaturePython Template Class exists various `imp-><method name>()` calls.

Each of these correspond to an available bound Python method.

For example, `imp->execute()` on line 193 means the `execute` method is available.

Note, `getPyObject()` and `init()` are special-cases and don't follow the above heuristic.

## See also

- FreeCAD GitHub: FeaturePython.h - public API
- FreeCAD GitHub: FeaturePythonT template class
- FreeCAD Forum Discussion: Scripted Objects Complete Method Reference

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
