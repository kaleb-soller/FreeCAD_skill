# Drawing Openbrowser
<!-- source: https://wiki.freecad.org/Drawing_Openbrowser | version: 26.3 | category: User_Documentation -->

Clip Ortho Views Drawing Workbench The **Drawing Workbench** is no longer included after version 0.20.
 The TechDraw Workbench is its more advanced replacement.

| Drawing Openbrowser |
| Menu location |
|---|
| Drawing → Open Browser |
| Workbenches |
|---|
| Drawing, Complete |
| Default shortcut |
|---|
| none |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

This command allows you to display a selected Drawing page using FreeCAD's internal web browser. The normal Drawing page viewer of FreeCAD is based on Qt's built-in SVG rendering module, which only supports a tiny subset of the full SVG specification. As a result, some more advanced SVG features, such as pattern fills or multiline texts are not supported by this viewer. The FreeCAD internal web browser, however, is built on webkit, which is one of the best SVG renderers available, and will correctly render your page with all its features.

## Usage

1. Create a Drawing page
2. Add some views or other content to your page
3. Refresh the view if a Drawing view wasn't opened
4. Press the Drawing Openbrowser button

## Limitations

- A page opened in the web browser will not refresh automatically on changes. You must use right-click → reload manually.
Clip Ortho Views Drawing Workbench Drawing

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
