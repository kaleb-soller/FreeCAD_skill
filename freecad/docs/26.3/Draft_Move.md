# Draft Move
<!-- source: https://wiki.freecad.org/Draft_Move | version: 26.3 | category: User_Documentation -->

AnnotationStyleEditor Rotate Draft

| Draft Move |
| Menu location |
|---|
| Modification → Move Modify → Move |
| Workbenches |
|---|
| Draft, BIM |
| Default shortcut |
|---|
| MV |
| Introduced in version |
|---|
| 0.7 |
| See also |
|---|
| Draft SubelementHighlight |
|  |

## Description

The **Draft Move** command moves or copies selected objects from one point to another. In subelement mode the command moves selected points and edges, or copies selected edges, of Draft Lines and Draft Wires.

The command can be used on 2D objects created with the Draft Workbench or Sketcher Workbench, but also on many 3D objects such as those created with the Part Workbench, PartDesign Workbench or BIM Workbench.

Moving an object from one point to another

## Usage

See also: Draft Snap and Draft Constrain.

1. Optionally select one or more objects, or one or more subelements of Draft Lines or Draft Wires.
2. There are several ways to invoke the command:

  - Press the Move button.
  - Draft: Select the **Modification →  Move** option from the menu.
  - BIM: Select the **Modify →  Move** option from the menu.
  - Use the keyboard shortcut: M then V.

3. If you have not yet selected an object: select an object in the 3D View.
4. The **Move** task panel opens. See Options for more information.
5. If subelements have been selected: check the **Modify subelements** checkbox to switch on subelement mode.
6. Pick the first point, the base point, in the 3D View, or type coordinates and press the  Enter Point button.
7. Pick the second point, the target point, in the 3D View, or type coordinates and press the  Enter Point button.

## Options

The single character keyboard shortcuts available in the task panel can be changed. See Draft Preferences. The shortcuts mentioned here are the default shortcuts.

- To manually enter coordinates enter the X, Y and Z component, and press Enter after each. Or you can press the  Enter Point button when you have the desired values. It is advisable to move the pointer out of the 3D View before entering coordinates.
- Typing a value into any input field locks that field automatically: a lock icon appears in the spinbox and the 3D cursor no longer updates that value. Locked fields also constrain the cursor in the 3D view. Click the lock icon, double-click the field, or clear the value to unlock it. introduced in 26.3
- To use polar coordinates enter a value for the **Length** and a value for the **Angle**, and press Enter after each.
- Check the **Angle** checkbox to constrain the pointer to the specified angle.
- Press L to change the focus from the **X** input box to the **Length** input box and back. Depending on the input box that receives the focus the **Angle** checkbox is checked or unchecked.
- Press R or click the **Relative** checkbox to toggle relative mode. If relative mode is on, the coordinates of the second point are relative to the first point, else they are relative to the coordinate system origin.
- Press G or click the **Global** checkbox to toggle global mode. If global mode is on, coordinates are relative to the global coordinate system, else they are relative to the working plane coordinate system.
- Press N or click the **Continue** checkbox to toggle continue mode. If continue mode is on, the command will restart after finishing. This mode really only makes sense if copy mode is switched on. Depending on the **Select base objects after copying** preference, either the original objects are selected for the next command call or the copies that were created last. See Preferences.
- Press C or click the **Copy** checkbox to toggle copy mode. If copy mode is on, the command will create moved copies instead of moving the original objects.
- Press B or click the **Modify subelements** checkbox to toggle subelement mode. If subelement mode is on, the command will use the selected subelements instead of the whole objects. The subelements must belong to Draft Lines or Draft Wires.
- If copy mode and subelement mode are both on, and edges of Draft Wires are selected, new wires will be created from those edges.
- Holding down Alt after picking the base point will also toggle copy mode. While Alt is held down multiple target points can be picked. Release Alt to finish the command and see the created copies.
- Press S to switch Draft snapping on or off.
- Press Esc or the Close button to abort the command.

## Notes

- An Object that is attached cannot be moved with the Draft Move command. To move it either its Data**Support** object has to be moved, or its Data**Attachment Offset** has to be changed.

## Preferences

See also: Preferences Editor and Draft Preferences.

- To change the initial focus of the task panel to the **Length** input box: **Edit → Preferences → Draft → General → Set focus on Length instead of X coordinate**. Note that you must move the pointer in the 3D View for the change to take effect.
- To reselect the base objects after copying objects: **Edit → Preferences → Draft → General → Select base objects after copying**.

## Scripting

See also: Autogenerated API documentation and FreeCAD Scripting Basics.

To move objects use the `move` method of the Draft module.

```
moved_list = move(objectslist, vector, copy=False)

```

- `objectslist` contains the objects to be moved. It is either a single object or a list of objects.
- `vector` is the displacement.
- If `copy` is `True` copies are created instead of moving the original objects.
- `moved_list` is returned with the original moved objects, or with the new copies. It is either a single object or a list of objects, depending on `objectslist`.

Example:

```
import FreeCAD as App
import Draft

doc = App.newDocument()

polygon1 = Draft.make_polygon(5, radius=1000)
polygon2 = Draft.make_polygon(3, radius=500)
polygon3 = Draft.make_polygon(6, radius=220)

Draft.move(polygon1, App.Vector(500, 500, 0))
Draft.move(polygon1, App.Vector(500, 500, 0))
Draft.move(polygon2, App.Vector(1000, -1000, 0))
Draft.move(polygon3, App.Vector(-500, -500, 0))

list1 = [polygon1, polygon2, polygon3]

vector = App.Vector(-2000, -2000, 0)
list2 = Draft.move(list1, vector, copy=True)
list3 = Draft.move(list1, -2*vector, copy=True)

doc.recompute()

```

AnnotationStyleEditor Rotate Draft Draft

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
