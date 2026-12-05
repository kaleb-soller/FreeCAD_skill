# Drawing View
<!-- source: https://wiki.freecad.org/Drawing_View | version: 26.3 | category: User_Documentation -->

New A3 landscape drawing Annotation Drawing Workbench The **Drawing Workbench** is no longer included after version 0.20.
 The TechDraw Workbench is its more advanced replacement.

| Drawing View |
| Menu location |
|---|
| Drawing → Insert view in drawing |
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
| Drawing Landscape A3 |
|  |

This tool creates a new view of the selected object in the active drawing sheet.

### Usage

Select an object either in the 3D view or the Project tree, then click on the Drawing View tool. By default, a top view scaled at 1:1 (real scale) will be placed at the top left of the page. It may not be visible if it's too small or too big for the page.

A **View** object is added to the **Page** object in the Project tree. For subsequent views, a three-digit number will be appended to the name. Click on the arrow in front of the Page object to unfold it and display the views it contains.

If only the object is selected in the Project Tree, the view is added to the first page of the project. If you have multiple pages in your project please select the object and the page it should be added to. Then click on the icon to add the view to the selected page.

### Modify an existing view

Unfold the Page object in the Project tree, and select the View. Its parameters can be edited in the Property View Data tab.

Isometric view with smooth lines visibility off Isometric view with smooth lines visibility on

- **Label**: changes the view's label in the Project tree. You can also click on the View in the tree and right-click → Rename, or press F2.
- **Rotation**: rotates the view. For example, an isometric view will require a 60 degree rotation (see also Direction parameter below)
- **Scale**: sets the view scale.
- **X**: sets the view's horizontal position on the page in millimeters.
- **Y**: sets the view's vertical position on the page in millimeters. Please note that coordinate (0,0) is located at the top left of the page, so the higher the number, the lower in the page the view will be.
- **Direction**: changes the view direction. It is set by xyz values that define a vector normal to the page. Top view will be (0,0,1), and isometric will be (1,1,1). Values can be negative.
- **Show Hidden Lines**: toggles the hidden lines visibility on or off by selecting *True* or *False*.
- **Show Smooth Lines**: toggles the smooth lines visibility on or off by selecting *True* or *False*. Smooth lines are also called tangency edges. These edges indicate surface changes between tangent surfaces.

### Other

If you are looking for persective-orthographic toggling in 3D view check Std PerspectiveCamera and Std OrthographicCamera

New A3 landscape drawing Annotation Drawing Workbench

Drawing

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
