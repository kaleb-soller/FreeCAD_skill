# PartDesign Sprocket
<!-- source: https://wiki.freecad.org/PartDesign_Sprocket | version: 26.3 | category: User_Documentation -->

Involute Gear Shaft Design Wizard PartDesign

| PartDesign Sprocket |
| Menu location |
|---|
| Part Design → Sprocket |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| Gear Workbench |
|  |

## Description

The PartDesign Sprocket tool allows you to create a 2D profile of a sprocket (or chainwheel). It can be padded with the PartDesign Pad feature.

## Usage

1. Optionally activate the correct body.
2. Select the **Part Design →  Sprocket** option from the menu.
3. Set the Data**Number Of Teeth** and the Data**Sprocket Reference**.
4. Click OK.
5. If there was no active body: drag and drop the sprocket into a body for the application of further features like padding.

## Properties

- Data**Number Of Teeth**: Number of teeth
- Data**Sprocket Reference**: The sprocket type. A list of sprocket definitions. The list includes ANSI and ISO-norms as well as some bicycle and motorcycle sprocket definitions.
- Data**Pitch**: Distance between two teeth
- Data**Roller Diameter**: Diameter of the chain rollers the sprocket is designed for
- Data**Thickness**:The principal thickness of the sprocket. **Note:** The sprocket cannot just be padded with this thickness because the teeth have side chamfers. Therefore look at the sprocket definition to model a valid 3D sprocket.

Involute Gear Shaft Design Wizard PartDesign PartDesign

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
