# User hub
<!-- source: https://wiki.freecad.org/User_hub | version: 26.3 | category: Seed -->

---

This is the main help area for newcomers to FreeCAD.

FreeCAD is in continuous development, so there may be missing or outdated information. If you cannot find the information that you need, don't hesitate to ask in the FreeCAD forum.

If you'd like to contribute to FreeCAD, please donate, and see the Help FreeCAD page for other ways to contribute. If you'd like to edit this wiki read the WikiPages for the general guidelines that you should follow.

If you would like to know how FreeCAD started years ago visit the History page.

## Using FreeCAD

### Introduction

- Application Overview: A general overview of FreeCAD
- Installing: How to install FreeCAD on Windows, Linux and Mac
- Installing additional components: How to install additional third-party components that can work together with FreeCAD.
- Getting started: A quick overview of the available tools
- FAQ: Frequently asked questions
- Tutorials covering different parts of FreeCAD

#### Migrating from other software?

- Workarounds
- Migrating to FreeCAD from Fusion360
- Migrating to FreeCAD from OnShape
- Migrating to FreeCAD from SolidWorks
- Migrating to FreeCAD from Revit
- FreeCAD BIM migration guide
- BIM applications compatibility table

### Basic application

- Interface: the FreeCAD interface is composed of various graphical elements on the screen, including the 3D View, the Tree View, the Property View, the Task Panel, and the Python Console.
- Mouse navigation: the different types of using the mouse or trackpad to navigate in the 3D View.
- Selection methods: the different methods of selecting objects in the software.
- Objects naming: FreeCAD objects have a read-only `Name` that uniquely identifies them, and a `Label` which is user editable.
- Preferences Editor: the system that allows you to control many properties of the base system and of the individual workbenches.
- File formats: the different file formats that FreeCAD can read and write.

### Workbenches

Workbenches are collections of tools used for specific tasks. The workbenches listed below are bundled with every FreeCAD installation.

introduced in 1.1: Some rarely used workbenches are disabled by default. These are marked with `D` below. A disabled workbench can be enabled in the preferences. Disabled workbenches can still be activated via the  menu of TabBar Workbench selector.

- Standard tools. These commands and tools are present in all workbenches.

-  The Assembly Workbench for building and solving mechanical assemblies. introduced in 1.0

-  The BIM Workbench for working with architectural elements and creating BIM models. It combines the Arch Workbench and the formerly external BIM Workbench available in 0.21 and below.

-  The CAM Workbench is used to produce G-Code instructions. This workbench was called "Path Workbench" in 0.21 and below.

-  The Draft Workbench contains 2D tools and basic 2D and 3D CAD operations.

-  The FEM Workbench provides Finite Element Analysis (FEA) workflow.

-  The Inspection Workbench is made to give you specific tools for examination of shapes. Still in the early stages of development. `D`

-  The Material Workbench handles the FreeCAD material system. introduced in 1.0

-  The Mesh Workbench for working with triangulated meshes.

-  The OpenSCAD Workbench for interoperability with OpenSCAD and repairing constructive solid geometry (CSG) model history. `D`

-  The Part Workbench for working with geometric primitives and boolean operations.

-  The PartDesign Workbench for building Part shapes from sketches.

-  The Points Workbench for working with point clouds.

-  The Reverse Engineering Workbench is intended to provide specific tools to convert shapes/solids/meshes into parametric FreeCAD-compatible features.

-  The Robot Workbench for studying robot movements. Currently unmaintained. `D`

-  The Sketcher Workbench for working with geometry-constrained sketches.

-  The Spreadsheet Workbench for creating and manipulating spreadsheet data.

-  The Surface Workbench provides tools to create and modify surfaces. It is similar to the Part Builder Face from edges option.

-  The TechDraw Workbench for producing technical drawings from 3D models.

-  The Test Framework Workbench is for debugging FreeCAD. `D`

### Macros

Macros are relatively small snippets of Python code that perform a simple or a complex task that is not available in the base FreeCAD system.

Power users have written various macros to enhance FreeCAD with more capabilities.

Since FreeCAD 0.17, many macros can be installed using the Addon Manager. For a list of the macros refer to the Macros recipes page. For manual installation see How to install macros.

### External workbenches

When many macros or functions are developed together, and are organized in toolbars and menus, they can become a new workbench.

External workbenches are collections of functions that are not part of the base FreeCAD system, usually developed by experienced users, and targeting a particular need.

Since FreeCAD 0.17, many workbenches can be installed using the Addon Manager. For manual installation see How to install additional workbenches.

## Reference

- Commands Reference: A complete list of the available FreeCAD commands.

## Online Help

This is the official FreeCAD online help. Please note that the whole online help system is currently being reworked. It will be used to generate a .CHM file, that will be distributed with the binary packages of FreeCAD. At the moment the online help summarizes some of the most complete sections of this wiki.

- Online help system - Table of Contents

## More

- The Power users hub is the place to go if you would like to see more advanced use of FreeCAD.
- The FreeCAD Community Portal lists projects made by community members around FreeCAD.
- Don't understand a term or phrase as used in FreeCAD? Try the Glossary page.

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
