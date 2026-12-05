# Viewprovider
<!-- source: https://wiki.freecad.org/Viewprovider | version: 26.3 | category: Poweruser_Documentation -->

## Introduction

Viewproviders are classes that define the way objects will look like in the Tree View and the 3D View, and how they will interact with certain graphical actions such as selection.

They complement the scripted objects. While the base class of the scripted object defines its *Data* Properties, the viewprovider defines its *View* Properties. These view properties are not essential information of the object, as they only indicate superficial information like line width, line color, face color, etc. In a terminal only session, the viewprovider is not loaded because there will be no interface to manipulate those visible properties.

Like with data properties, view properties are accessible from the Property View.

## Python Viewproviders

The viewproviders classes usually include `ViewProvider` in their name. They are assigned on the `ViewObject` attribute of the base object.

In this example, we define two properties for the viewprovider, only if the properties don't already exist, and assign their default values. We also define the `onChanged` method that runs every time a property changes. We need to test the property by name, and then we will call one of two methods that will do the actual work of updating the pattern or setting its size.

```
# views/view_custom.py
class ViewProviderCustom:
    """Viewprovider of the custom object."""

    def __init__(self, vobj):
        self.Object = vobj.Object

        self._set_properties(vobj)
        vobj.Proxy = self

    def _set_properties(self, vobj):
        if not hasattr(vobj, "Pattern"):
            vobj.addProperty("App::PropertyEnumeration",
                             "Pattern",
                             "Custom",
                             "Defines a hatch pattern for this object.")
            vobj.Pattern = ["None", "diagonals", "cross", "brick"]

        if not hasattr(vobj, "PatternSize"):
            vobj.addProperty("App::PropertyFloat",
                             "PatternSize",
                             "Custom",
                             "Defines the size of the hatch pattern.")
            vobj.PatternSize = 1

    def onChanged(self, vobj, prop):
        if prop in "Pattern":
            self._set_pattern(vobj.Pattern)
        if prop in "PatternSize":
            self._set_size(vobj.PatternSize)

    def _set_pattern(self, pattern):
        ...

    def _set_size(self, size):
        ...

```

The normal workflow is to first add the object proxy class, for example, `CustomObject`, and then the viewprovider, for example, `ViewProviderCustom`. The viewprovider can only be assigned when we have verified that the graphical interface is available, as otherwise the `ViewObject` attribute doesn't exist, and it will be an error to use this element as input for our class.

```
import FreeCAD as App
import objects.custom as custom
import views.view_custom as view_custom

doc = App.newDocument()
obj = doc.addObject("Part::FeaturePython", "Custom")

custom.CustomObject(obj)

if App.GuiUp:
    view_custom.ViewProviderCustom(obj.ViewObject)

```

## Custom icons

By implementing the `getIcon` method, you can specify the icon that will be shown in the Tree View in the upper part of the Combo View.

The return value can be the full path to an icon.

```
import os
some_path = "/home/user/.FreeCAD/custom_icons"

class ViewProviderCustom:
    ...

    def getIcon(self):
        return os.path.join(some_path, "my_icon.svg")

```

The relative path to an icon inside a compiled resource file.

```
import MyModule_rc.py

class ViewProviderCustom:
    ...

    def getIcon(self):
        return ":/icons/my_icon.svg"

```

A raw XPM icon, which is essentially ASCII art.

```
import MyModule_rc.py

class ViewProviderCustom:
    ...

    def getIcon(self):
        return """
               /* XPM */
               static char *Some_icon_xpm[] = {
               /* columns rows colors chars-per-pixel */
               "16 16 3 1 ",
               "  c None",
               ". c #D71414",
               "+ c #AA1919",
               /* pixels */
               "                ",
               "  +          +  ",
               " +.+        +.+ ",
               "  +.+      +.+  ",
               "   +        +   ",
               "      ++++      ",
               "     +....+     ",
               "     +...++     ",
               "     +..+++     ",
               "     +.++.+     ",
               "      ++++      ",
               "   +        +   ",
               "  +.+      +.+  ",
               " +.+        +.+ ",
               "  +          +  ",
               "                "
               };
               """

```

See various examples in Custom icon in tree view. Power user documentation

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
