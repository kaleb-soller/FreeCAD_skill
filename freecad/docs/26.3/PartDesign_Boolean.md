# PartDesign Boolean
<!-- source: https://wiki.freecad.org/PartDesign_Boolean | version: 26.3 | category: User_Documentation -->

Subtractive Wedge Fillet PartDesign

| PartDesign Boolean |
| Menu location |
|---|
| Part Design → Boolean Operation |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| *None* |
|  |

## Description

The PartDesign Boolean tool imports one or more PartDesign Bodies or PartDesign Clones (designated as "tool bodies") into the active PartDesign Body and applies a Boolean operation (fuse, cut or common). Tool bodies can be placed anywhere in the document relative to the active Body; their placement is correctly respected during the operation introduced in 26.3.

On the left: active body (A) with tool bodies (B) and (C); result on the right after a Boolean Cut.

## Usage

1. Activate the Body which is to receive the Boolean feature. ***Note**: It is important that neither the active Body nor any of the features it contains be selected!*
2. There are several ways to invoke the tool:

  - Press the Boolean Operation button.
  - Select the **Part Design →  Boolean Operation** option from the menu.

3. In **Boolean Parameters**, click on the Add Body button. The active body temporarily disappears from the 3D View to facilitate tool body selection.
4. In the 3D View, select the Body to use in the Boolean feature. Repeat to add more Bodies.
5. Select the type of Boolean operation in the drop down menu (Fuse, Cut or Common)
6. Click OK.

Alternatively, objects can be selected prior to pressing the Boolean button. They will be added automatically. When pre-selecting you are not restricted to Bodies. PartDesign ShapeBinder, PartDesign SubShapeBinder and even solids created with other workbenches can then also be selected.

## Options

- **Fuse:** merges the tool body or bodies to the active body.
- **Cut:** subtracts the tool body or bodies from the active body.
- **Common:** extracts the intersection from the selected body or bodies with the active body
- Press the Remove Body button to remove a body, by selecting it in the 3D View.

## Properties

- Data**Type**: sets the Boolean operation (Fuse, Cut, Common)
- Data**Fuzzy Tolerance**: overrides the default tolerance used by the Boolean operation. introduced in 26.3
- Data**Label**: name given to the operation, this name can be changed at convenience.
- Data**Group**: lists the tool bodies.
- View**Display**: sets the display between 2 modes:

  - Result (default): displays the result of the Boolean feature. In this mode, the tool Bodies cannot be displayed in their original state, even when their visibility is toggled on.
  - Tools: displays the tool Bodies in their original state. This mode is useful when tool Bodies need to be edited, or used in later operations.

- View**Selectable**: true or false. If set to false, the feature cannot be selected in the 3D View.
- View**Visibility**: true or false. Toggles the feature's visibility in the 3D View.

## Limitations

- For Common to work with more than one tool body, they must all intersect each other along with the active Body.
- Tool bodies adopted the local origin of the active Body, requiring the active Body's placement to be reset to the origin before applying the Boolean feature to get correct results. 1.1 and below

Subtractive Wedge Fillet PartDesign PartDesign

- **Helper tools:** New Body, New Sketch, Attach Sketch, Edit Sketch, Validate Sketch, Check Geometry, Sub-Shape Binder, Clone

---

- **Modeling tools:**

  - **Additive tools:** Pad, Revolution, Additive Loft, Additive Pipe, Additive Helix, Additive Box, Additive Cylinder, Additive Sphere, Additive Cone, Additive Ellipsoid, Additive Torus, Additive Prism, Additive Wedge
  - **Subtractive tools:** Pocket, Hole, Groove, Subtractive Loft, Subtractive Pipe, Subtractive Helix, Subtractive Box, Subtractive Cylinder, Subtractive Sphere, Subtractive Cone, Subtractive Ellipsoid, Subtractive Torus, Subtractive Prism, ‎Subtractive Wedge
  - **Boolean:** Boolean Operation

---

- **Dress-up tools:** Fillet, Chamfer, Draft, Thickness, Defeaturing
- **Transformation tools:** Mirror, Linear Pattern, Polar Pattern, Circular Pattern, Path Pattern, Point Pattern, Multi-Transform, Scale

---

- **Additional tools:** Shape Binder, Involute Gear, Sprocket, Shaft Design Wizard
- **Context menu:** Set Tip, Move Object To…, Move Feature After…, Toggle Suppressed
- **Preferences:** Preferences, Fine tuning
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
