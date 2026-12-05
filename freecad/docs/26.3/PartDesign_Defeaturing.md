# PartDesign Defeaturing
<!-- source: https://wiki.freecad.org/PartDesign_Defeaturing | version: 26.3 | category: User_Documentation -->

Thickness Mirrored PartDesign

| PartDesign Defeaturing |
| Menu location |
|---|
| Part Design → Defeaturing |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| Part Defeaturing |
|  |

## Description

The **PartDesign Defeaturing** tool is a parametric dress-up feature that removes one or more selected faces from a PartDesign Feature and heals resulting gaps by extending adjacent faces. Unlike the non-parametric Part Defeaturing tool, this feature stays linked to the base feature and updates automatically when it changes.

This is useful for simplifying imported or heavily featured models, for example removing fillets, chamfers, holes, bosses, or other local details that are not needed for a given purpose, such as FEM analysis, 3D printing, or sharing a simplified model.

## Usage

1. Select one or more faces of a PartDesign Feature to remove.
2. There are several ways to invoke the tool:

  - Press the Defeaturing button.
  - Select the **Part Design →  Defeaturing** option from the menu.

3. The **Defeaturing Parameters** task panel opens, listing the selected faces.
4. Optionally press the Select toggle button to add more faces to the list, or select one or more entries and press Delete (or use the context menu) to remove them.
5. A live preview highlights the changed geometry: material removed from the base shape (e.g. filling in a defeatured hole) and material added compared to the base shape (e.g. the filled volume of a removed fillet) are shown together.
6. Press the OK button to confirm.

## Properties

### Data

Dress-up

- Data**Base** (`LinkSub`): the faces selected to be removed from the base feature.

Part Design

- Data**Refine** (`Bool`): true or false. Cleans up residual edges left after the operation. This property is initially set according to the user's settings (found in **Preferences → Part Design → General → Model settings**).

## Limitations

- If no faces are selected, an empty Defeaturing feature is created and a warning is printed to the Report view.
- If the removed faces cannot be healed into a single solid by extending adjacent faces, the operation fails with an error.
- Like other dress-up features, Defeaturing depends on the topological naming of the referenced faces; renaming or restructuring earlier features may require reselecting the faces.

Thickness Mirrored PartDesign PartDesign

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
