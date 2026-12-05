# Drawing Workbench
<!-- source: https://wiki.freecad.org/Drawing_Workbench | version: 26.3 | category: User_Documentation -->

Index The **Drawing Workbench** is no longer included after version 0.20.
 The TechDraw Workbench is its more advanced replacement. Drawing workbench icon

## Introduction

The Drawing module allows you to put your 3D work on paper. That is, to put views of your models in a 2D window and to insert that window in a drawing, for example a sheet with a border, a title and your logo and finally print that sheet.

## Tools

These are tools for creating, configuring and exporting 2D drawing sheets

- Open scalable vector graphic: Opens a drawing sheet previously saved as an SVG file

- New A3 landscape drawing: Creates a new drawing sheet from FreeCAD's default A3 template

- Insert a view: Inserts a view of the selected object in the active drawing sheet

- Annotation: Adds an annotation to the current drawing sheet

- Clip: Adds a clip group to the current drawing sheet

- Open Browser: Opens a preview of the current sheet in the browser

- Ortho Views: Automatically creates orthographic views of an object on the current drawing sheet

- Symbol: Adds the contents of a SVG file as a symbol on the current drawing sheet

- Draft View: Inserts a special Draft view of the selected object in the current drawing sheet

- Spreadsheet View: Inserts a view of a selected spreadsheet in the current drawing sheet

- Save sheet: Saves the current sheet as a SVG file

- Project Shape: Creates a projection of the selected object (Source) in the 3D view.

- *Note:* the Draft Drawing tool is used with Draft objects. It has some additional capabilities over the Drawing tools, and supports specific objects like Draft dimensions.

## Workflow

The document contains a 3D shape object (leg) from which we want to produce a drawing. Therefore a "Page" is created. A page it's instantiated from a template, for example, the "A3_Landscape" template. The template is an SVG document which can hold a page frame, a logo, and other elements.

In this page we can insert one or more views. Each view has a position on the page, a scale factor, and additional properties. Every time the page or the view or the referenced object changes, the page is regenerated and the page display updated.

## Scripting

At the moment the graphical user interface workflow is very limited, so the scripting API is more interesting.

See the Drawing API example page for a description of the functions used to create drawing pages and views.

## Extending the Drawing Module

Some notes on the programming side of the drawing module will be added to the Drawing Documentation page. This is to help quickly understand how the drawing module works, enabling programmers to rapidly start programming for it.

## External links

- Intro to mechanical drawing on Youtube - by Normal Universe

Index Drawing

- **Tools:** Open SVG, New A3 page, View, Annotation, Clip, Open browser, Ortho views, Symbol, Draft Drawing, Spreadsheet view, Save, Project shape

---

- **Additional:** Drawing Dimensioning Addon; Drawing programming documentation, Drawing API example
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
