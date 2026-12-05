# PartDesign CoordinateSystem
<!-- source: https://wiki.freecad.org/PartDesign_CoordinateSystem | version: 26.3 | category: User_Documentation -->

PartDesign This tool is not available in 1.1 and above. Use Part CoordinateSystem instead.

| PartDesign CoordinateSystem |
| Menu location |
|---|
| Part Design → Create a local coordinate system |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.18 |
| See also |
|---|
| PartDesign Point, PartDesign Line, PartDesign Plane |
|  |

## Description

Creates a **local coordinate system** which can be used as reference for other datum geometry. It also helps identify the orientation of the referenced datum geometry in 3D space.

Local coordinate system originating out of a datum plane's origin.

## Usage

1. Press the Create a local coordinate system button.
2. Define Coordinate System parameters. Select a first reference in the 3D view to filter the available attachment modes.
3. Depending on the selected reference, there may be one or more attachment modes available in the the list. The most likely one will automatically be selected and shown in bold in the list. The text *Attached with mode* along with the attachment mode name will appear in green at the top of the Parameters panel.
4. To add an additional reference, press the next Reference button. Once pressed its label changes to *Selecting...* until a selection is made.
5. Select an attachment mode in the list.
6. Define Attachment Offset values.
7. Press OK.

## Options

Double-click the **Local_CS** label in the Model tree or right-click and select **Edit datum** in the contextual menu to edit its parameters. For more details about Attachment mode and Attachment offset, see Attachment.

## Preferences

See PartDesign Plane.

## Properties

### Data

- Data**MapMode**: lists the attachment mode used.
- Data**Attachment Reversed**: indicates if the coordinate system is reversed in orientation.
- Data**Attachment Offset**: applies a transformation (translation and rotation) in reference to the attachment placement.
- Data**Placement**: indicates the coordinates and alignment of the coordinates system´s origin .
- Data**Label**: name given to the object, this name can be changed at convenience.

## Scripting

```
lcs = App.activeDocument().addObject( 'PartDesign::CoordinateSystem', 'LCS' )

```

PartDesign PartDesign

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
