# Command
<!-- source: https://wiki.freecad.org/Command | version: 26.3 | category: Poweruser_Documentation -->

## Introduction

A command is what is being executed when you press a toolbar button or type a keyboard shortcut. It can be a very simple action, like changing the zoom level of the 3D view or rotating the point of view, or a complex system that will open dialog boxes and wait for the user to perform specific tasks.

Each FreeCAD command has a unique name, that appears in the :Category:Command Reference page. Commands can be launched by a toolbar button, a menu item, or from a python script or the Python console, by running:

```
FreeCADGui.runCommand("my_Command_Name")

```

## Background

FreeCAD commands are defined per workbench. Workbenches will normally add their command definitions at FreeCAD init time, so the command exists and is available as soon as FreeCAD is started, no matter if the corresponding workbench has been activated yet or not. In some cases however, the workbench author might have decided to not overload/burden the FreeCAD startup process and therefore loaded the command definitions only at workbench init. In those cases, the command will only be available after the workbench has been activated (you have switched to it at least once with the workbench selector).

As most of them require user interaction, FreeCAD commands are only available in GUI-mode, and not in console mode. However, for convenience, most FreeCAD commands will either have a corresponding python function (like `Part.makeBox` or `Draft.makeLine`), or will execute code that is very easy to replicate in a python script and/or macro.

Commands can be defined either in C++ or in Python.

## Commands defined in C++

Example of a C++ command definition, usually defined following the structure Mod/ModuleName/Gui/Command.cpp.

```
DEF_STD_CMD_A(StdCmdMyCommand);

StdCmdMyCommand::StdCmdMyCommand()
  : Command("Std_My_Command")
{
    sGroup        = QT_TR_NOOP("File");
    sMenuText     = QT_TR_NOOP("My Command");
    sToolTipText  = QT_TR_NOOP("Runs my command in the active document");
    sWhatsThis    = "Std_MyCommand";
    sStatusTip    = QT_TR_NOOP("Runs my command in the active document");
    sPixmap       = "MyCommand.svg";
    sAccel        = "Ctrl+A";
}

void StdCmdExport::activated(int iMsg)
{
    // place here the code to be executed when the command is ran
}

bool StdCmdMyCommand::isActive(void)
{
    // here you have a chance to return true or false depending if your command must be shown as active or inactive (greyed).
}

// the command must be "registered" in FreeCAD's command system
CommandManager &rcCmdMgr = Application::Instance->commandManager();
rcCmdMgr.addCommand(new StdCmdMyCommand());

```

## Commands defined in Python

Example of a Python command definition, it can be placed in a directory like Mod/ModuleName/tools/commands.py.

```
from PySide.QtCore import QT_TRANSLATE_NOOP

class MyCommand:
    """Explanation of the command."""

    def __init__(self):
        """Initialize variables for the command that must exist at all times."""
        pass

    def GetResources(self):
        """Return a dictionary with data that will be used by the button or menu item."""
        return {'Pixmap': 'MyCommand.svg',
                'Accel': "Ctrl+A",
                'MenuText': QT_TRANSLATE_NOOP("My_Command", "My Command"),
                'ToolTip': QT_TRANSLATE_NOOP("My_Command", "Runs my command in the active document")}

    def Activated(self):
        """Run the following code when the command is activated (button press)."""
        print("Activated")

    def IsActive(self):
        """Return True when the command should be active or False when it should be disabled (greyed)."""
        return True

# The command must be "registered" with a unique name by calling its class.
FreeCADGui.addCommand('My_Command', MyCommand())

# Important note for translations:
# The context used in QT_TRANSLATE_NOOP must be the name of the command. (My_Command in this example)

```

## Examples

See Line drawing function. Power user documentation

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
