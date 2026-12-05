# Draft SetStyle
<!-- source: https://wiki.freecad.org/Draft_SetStyle | version: 26.3 | category: User_Documentation -->

SelectPlane ToggleConstructionMode Draft

| Draft SetStyle |
| Menu location |
|---|
| Utilities → Set Style |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| Draft: SS |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Draft AnnotationStyleEditor, Draft ApplyStyle |
|  |

## Description

The **Draft SetStyle** command sets the default style for new objects.

This page has been updated for version 1.1.

The two tabs (introduced in 1.0) of the Style settings task panel

## Usage

1. There are several ways to invoke the command:

  - Press the  button in the Draft Tray. Depending on the current style settings this button can look different.
  - Draft: Select the **Utilities →  Set Style** option from the menu, or from the Tree View or 3D View context menu.
  - Draft: Use the keyboard shortcut: S then S.

2. The **Style Settings** task panel opens. See Options for more information.
3. Optionally change one or more settings.
4. Press the OK button to save the settings.
5. The button in the Draft Tray is updated.

## Options

- From the dropdown list at the top of the task panel an exiting style preset can be selected.
- Press the  button to save the current style settings as a preset.
- On the **Shape** tab the following settings can be specified:

  - **Shape Appearance**

    - **Shape color**. Also called diffuse color. See here for an explanation of this and the next colors.
    - **Ambient shape color**. introduced in 1.0
    - **Emissive shape color**. introduced in 1.0
    - **Specular shape color**. introduced in 1.0
    - **Shape transparency**.
    - **Shape shininess**. introduced in 1.0

  - **Other**

    - **Line color**.
    - **Line width**.
    - **Point color**. introduced in 1.0
    - **Point size**. introduced in 1.0
    - **Draw style**.
    - **Display mode**.

- The settings on the **Annotation** tab apply to Draft Texts, Draft Dimensions and Draft Labels. The following settings can be specified (see Draft Text and Draft Dimension for details):

  - **Annotations** introduced in 1.1

    - **Scale multiplier**. This is the inverse of the scale set in the Draft Scale Widget. If the scale is `1:100` the multiplier is `100`. introduced in 1.0

  - **Texts**

    - **Font name**.
    - **Font size**. This is in fact the default line height, the letters are smaller.
    - **Line spacing factor**. Not used for dimensions.
    - **Text color**.

  - **Lines and Arrows**

    - **Line width**. introduced in 1.0
    - **Start arrow type**. introduced in 1.1
    - **Start arrow size**. introduced in 1.1
    - **End arrow type**. introduced in 1.1
    - **End arrow size**. introduced in 1.1
    - **Line and arrow color**. introduced in 1.0

  - **Dimensions**

    - **Show unit**.
    - **Unit override**.
    - **Dimension line overshoot**.
    - **Extension line length**.
    - **Extension line overshoot**.
    - **Text spacing**.

- Press the  Selected button to apply the settings to selected objects or groups. Objects can be selected while the task panel is open.
- Press the  Annotations button to apply the settings to all Draft Texts, Draft Dimensions and Draft Labels in the current document.
- Press the Cancel button to finish the command without saving the settings.

## Notes

- The settings on the **Shape** tab, except **Draw style** and **Display mode**, are not only used for Draft objects, but also for objects created with other workbenches.
- All settings, except **Draw style** and **Display mode**, can also be changed in the preferences. See PartDesign Preferences and Draft Preferences.
- Styles are saved in a file with a fixed name: StylePresets.json which is stored in FreeCAD's user Draft folder:

  - On Linux it is usually /home/<username>/.local/share/FreeCAD/Draft/.
  - On Windows it is %APPDATA%\FreeCAD\Draft\, which is usually C:\Users\<username>\Appdata\Roaming\FreeCAD\Draft\.
  - On macOS it is usually /Users/<username>/Library/Preferences/FreeCAD/Draft/.

SelectPlane ToggleConstructionMode Draft Draft

- **Drafting:** Line, Polyline, Fillet, Arc, Arc From 3 Points, Circle, Ellipse, Rectangle, Polygon, B-Spline, Cubic Bézier Curve, Bézier Curve, Point, Facebinder, ShapeString, Hatch
- **Annotation:** Text, Dimension, Label, Annotation Styles, Annotation Scale
- **Modification:** Move, Rotate, Scale, Mirror, Offset, Trimex, Stretch, Clone, Array, Polar Array, Circular Array, Path Array, Path Link Array, Point Array, Point Link Array, Twisted Path Array, Twisted Path Link Array, Edit, Highlight Subelements, Join, Split, Upgrade, Downgrade, Convert Wire/B-Spline, Draft to Sketch, Set Slope, Flip Dimension, Shape 2D View, Force 2D View Update

---

- **Draft Tray:** Working Plane, Set Style, Toggle Construction Mode, AutoGroup
- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid

---

- **Miscellaneous:** Apply Current Style, New Layer, Manage Layers, New Named Group, SelectGroup, Add to Layer, Add to Group, Add to Construction Group, Toggle Wireframe, Working Plane Proxy, Heal, Show Snap Toolbar
- **Additional:** Constraining, Pattern, Preferences, Import Export Preferences, DXF/DWG, SVG, OCA, DAT
- **Context menu:**

  - **Most objects:** Edit
  - **Layer container:** Add New Layer, Reassign Properties of All Layers, Merge Layer Duplicates
  - **Layer:** Activate Layer, Reassign Properties of Layer, Select Layer Contents
  - **Text and label:** Open Links
  - **Wire:** Flatten
  - **Working plane proxy:** Save Camera View, Save Visibility of Objects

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
