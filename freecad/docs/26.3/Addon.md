# Addon
<!-- source: https://wiki.freecad.org/Addon | version: 26.3 | category: User_Documentation -->

## Introduction

In FreeCAD and in this documentation, an addon is any component that is not part of the base installation, but that can be added to the system by certain methods.

## Different types

There are three types of addons:

- Macros: short snippets of Python code that provides a new tool or functionality in a single file ending with `.FCMacro`.
- Workbenches: collections of Python files that provide related Gui Commands (tools) centered around a particular topic, for example, tools to design cabinets, or tools to work with architecture, or tools to design boats, etc. These workbenches usually define new toolbars where commands are placed as buttons.
- Preference Packs: distributable collections of user preferences.

## Installation

The recommended way to install addons is with the Addon Manager.

But for macros and workbenches manual installation is also possible:

- How to install macros
- Installing more workbenches

## Information for developers

If you have developed a macro or workbench and want to see it included in the Addon Manager, read the contribution instructions in the FreeCAD-addons and FreeCAD-macros repositories. If you add your macro to the Macros recipes page, it will automatically be picked up by the Addon Manager.

See also:

- Distribution of a Python workbench
- Distribution of a C++ workbench

User documentation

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
