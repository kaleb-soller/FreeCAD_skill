# PartDesign Scaled
<!-- source: https://wiki.freecad.org/PartDesign_Scaled | version: 26.3 | category: User_Documentation -->

Multi-Transform Shape Binder PartDesign

| PartDesign Scaled |
| Menu location |
|---|
| *None* |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| PartDesign MultiTransform |
|  |

## Description

The PartDesign Scaled tool is one of the transformation options of Multi-Transform. Contrary to the other options it is not available as a separate tool. It turns a transformation result into a sequence of scaled objects with evenly distributed scale factors. Starting with the unscaled base feature of the previous transformation the scale factor increases or decreases until reaching the given value at the last item.

A linear pattern and a polar pattern → Scaled the linear pattern with 3 steps (occurrences) and the polar pattern with 12 steps

If there is no previous transformation within the Multi-Transform feature, scaled items will be placed at the same position as the base feature. This may result in unexpected shapes if the base feature isn't covered completely by the scaled object. And thus it is not recommended to use **Scale** as the first transformation of a Multi-Transform feature.

A base feature with a hole → Scaled object with 2 occurrences → Scaled object with 4 occurrences

## Usage

### Scaling a transformed feature

1. Do one of the following:

  - Double-click the MultiTransform object in the Tree View.
  - Right-click the MultiTransform object in the Tree View and select **Edit Multi-Transform** from the context menu.

2. The **Multi-Transform Parameters** task panel opens.
3. Right-click in the **Transformations** list and select **Add Scale Transformation** from the context menu.
4. A **Scale** item is added to the list and the task panel is extended at the bottom to allow to set the **Factor** and **Occurrences**. See Options for more information.
5. Press the OK bar at the bottom.
6. Press the OK button at the top to finish.

### Scaling a single feature

1. Select a feature of the current body in the Tree View.
2. There are several ways to invoke the tool:

  - Press the Multi-Transform button.
  - Select the **Part Design → Transformation Features →  Multi-Transform** option from the menu.

3. The **MultiTransform parameters** task panel opens. See above.

## Options

- **Factor**: The factor to which the last feature is scaled.
- **Occurrences**: Number of steps from unscaled (1) to **Factor** (including base and last feature).

  - A scaled transformation accepts the number of occurrences of the previous transformation as maximum value or any integer divisor of that number returning an integer result. So `12`, `6`, `4`, `3`, and `2` are valid for a Linear or Polar Pattern with 12 occurrences.
  - A scaled single feature accepts any integer number larger than 1.

## Notes

- The center of scaling is the features's center of gravity and that may cause:

  - A growing item to protrude on the opposite side of the parent feature.
  - A shrinking item to lose all contact with the parent feature and disappear.
  - A shrinking pocket to become an invisible cavity inside the parent feature.

Multi-Transform Shape Binder PartDesign PartDesign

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
