# Plot Workbench
<!-- source: https://wiki.freecad.org/Plot_Workbench | version: 26.3 | category: User_Documentation -->

Plot workbench icon

## Introduction

FreeCAD is able to perform plots using the matplotlib Python library. A module is provided to this end, as an external add-on in version 0.19 and as a core component from version 0.20 on. Older versions of FreeCAD are not covered in this documentation.

The produced plots offer the standard matplotlib tools to edit and save. On top of that, the Plot Workbench is provided as an external add-on offering more complete tools to edit the plot and save it. The add-on can be installed with the Add-on manager.

## Module

The module can be invoked in a Python console or in a macro. The first thing you must do is importing the module. In FreeCAD 0.19 you must first install the Plot Workbench using the Add-on manager, and then you can import Plot by typing:

```
from freecad.plot import Plot

```

Since FreeCAD 0.20 the Plot module is already packaged with the program, so you don't need to install any add-on, but just type:

```
from FreeCAD.Plot import Plot

```

After that, you can plot a straight line from (0,0) to (1,2) just simply typing:

```
Plot.plot([0, 1], [0, 2])

```

You can find more complex examples in the Plot Basic tutorial and the Plot MultiAxes tutorial.

## Workbench Tools

If you decide to install the Plot Workbench using the Add-on manager, you will have the following tools available to manage the plots created with the module:

- Save plot: Saves the plot in several formats. You can select the output size and resolution too.
- Axes: Add, remove or edit plot axes.
- Series: Edit series title and styling.
- Grid: Show/hide grid.
- Legend: Show/hide legend.
- Labels: Set labels.
- Positions: Set positions and sizes.

## Scripting

Since the Plot Workbench is a layer on top of `matplotlib`, you are free to use any function from this library on plot instances. See Scripting and macros for examples.

## Tutorial

- Plot Basic tutorial
- Plot MultiAxes tutorial

Plot

- **Tools:** Save, Axes, Series, Grid, Legend, Labels, Positions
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
