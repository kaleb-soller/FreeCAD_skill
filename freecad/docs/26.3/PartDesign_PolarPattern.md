# PartDesign PolarPattern
<!-- source: https://wiki.freecad.org/PartDesign_PolarPattern | version: 26.3 | category: User_Documentation -->

Linear Pattern Circular Pattern PartDesign

| PartDesign PolarPattern |
| Menu location |
|---|
| Part Design → Transformation Features → Polar Pattern |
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

The **PartDesign PolarPattern** tool creates a polar pattern of selected features or the active body .

A slot-shaped pocket (B) made on top of a base pad (A, also referred to as support) is used for a polar pattern. The result (C) is shown on the right.

introduced in 26.3: This tool allows to disable individual pattern elements and to edit each angle individually.

Existing rectangular base feature with PP-shaped additive feature → "Polar Pattern" preview mode with deactivated original element (red *x* symbols deactivate elements, green *+* symbols reactivate elements) and an individually set second to last angle (grey dimensions: general angles, red dimension: individual angle) → Resulting solid (PolarPattern feature)

## Usage

### Create

1. Optionally activate the correct Body.
2. Optionally select one or more features in the Tree View or the 3D View.
3. There are several ways to invoke the tool:

  - Press the Polar Pattern button.
  - Select the **Part Design → Transformation Features →  Polar Pattern** option from the menu.

4. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
5. The **Polar Pattern Parameters** task panel opens. See Options for more information.
6. Press the OK button to finish.

### Edit

1. Do one of the following:

  - Double-click the PolarPattern object in the Tree View.
  - Right-click the PolarPattern object in the Tree View and select **Edit Polar Pattern** from the context menu.

2. The **Polar Pattern Parameters** task panel opens. See Options for more information.
3. Press the OK button to finish.

## Options

- Choose the mode:

  - **Transform body**: Transforms the whole base feature's shape (default). introduced in 1.0
  - **Transform tool shapes**: Transforms the individual tool shapes of selected features.

    - To add features:

      1. Press the Add Feature button.
      2. Select a feature in the Tree View or the 3D View.
      3. Repeat to add more features.

    - To remove features:

      1. Press the Remove Feature button.
      2. Do one of the following:

        - Select a feature in the Tree View or the 3D View.
        - Select a feature in the list and press the Del key.
        - Right-click a feature in the list and select **Remove** from the context menu.

      3. Repeat to remove more features.

    - If there are several features in the pattern, their order can be important. See Ordering features.

- **Axis**:

  - Press the  button to reverse the direction of the pattern.
  - Specify the axis reference:

    - **Normal sketch axis**: The Z-axis of the sketch (only available for sketch-based features).
    - **Vertical sketch axis**: The Y-axis of the sketch (idem).
    - **Horizontal sketch axis**: The X-axis of the sketch (idem).
    - **Construction line #**: A separate entry for each construction line in the sketch (idem).
    - **Base X-axis**: The X-axis of the Body.
    - **Base Y-axis**: The Y-axis of the Body.
    - **Base Z-axis**: The Z-axis of the Body.
    - **Select reference…**: Select a Datum Line in the Tree View or a Datum Line or edge in the 3D View.

  - introduced in 1.0: Specify the angle **Mode**:

    - **Total Angle**: If the angle is less than 360°, the occurrences are evenly distributed from 0° (first occurrence) to the given angle (last occurrence). If the angle is 360°, the occurrences are evenly distributed around the circle. For n occurrences an angle of 360° is equivalent to an angle of 360°*(1-1/n).
    - introduced in 1.0: **Angular spacing**: Enter the angle from a given point on the first occurrence to the same point on the next occurrence. For n occurrences: TotalAngle=(n-1)*Spacing.

  - Specify the number of **Occurrences** (including the original feature).

- introduced in 26.3: The angle or offset and occurrence values can also be edited with On-View Parameters in the 3D View.
- If the **Recompute on change** checkbox is checked the view will update in real time.

## Ordering features

If some of the selected features are additive and others subtractive, their order can have have an impact on the final result. You can change the order by dragging individual features in the list.

Effect of the feature order

## Properties

### Data

Base

- Data**Originals** (`LinkList`): A list of selected features. Will be ignored, if the Data**Transform Mode** property is set to `Whole shape`.
- Data**Transform Mode** (`Enumeration`):
: `Features` (default)
: `Whole shape`.

Part Design

- Data**Refine** (`Bool`): Default is `True`. Refine shape (clean up redundant edges) after operations.
- Data**Fuzzy Tolerance** (`FloatConstraint`): Default is `-1.0`. Fuzzy tolerance:
: If value > 0: use the value
: If value = 0: leave default value
: If value < 0: determine value

PolarPattern

- Data**Axis** (`LinkSub`): The axis of rotation for the pattern. This can be a datum axis, a sketch axis, a circular edge, or the normal of a planar face.
: This is only used when the Data**Mode** property is set to `Extent`.
- Data**Reversed** (`Bool`): Default is `False`. Reverses the pattern direction from counter-clockwise (default) to clockwise.
- Data**Mode** (`Enumeration`): Selects how the pattern is dimensioned.
: `Extent`: Uses the total angle from the first to the last instance.
: `Spacing` (default): Uses the angle between consecutive instances.
- Data (ReadOnly)**Angle** (`Angle`): Default is `360.0 deg`. The total angle of the pattern, measured from the first to the last instance.
- Data**Offset** (`Angle`): Default is `50.0 deg`. The angular distance between each instance of the pattern.
: This is only used when the Data**Mode** property is set to `Spacing`.
- Data**Spacings** (`FloatList`): Default is `[-1.0]`. A list of custom angular spacings between instances. If a value is -1, the global 'Offset' is used for that spacing. The list should have one less item than the number of occurrences.
- Data**SpacingPattern** (`FloatList`): Default is `[0.0]`. Defines a repeating pattern of spacings. For example, a list of [10, 20] will create alternating spacings of 10mm and 20mm. (Experimental and subject to change. To enable this in the UI you can add a boolean parameter 'ExperiementalFeature' in Preferences/Mod/Part)
- Data**Occurrences** (`IntegerConstraint`): Default is `2`. The total number of instances in the pattern, including the original feature.

Transformation

- Data**Suppressed Indices** (`IntegerList`): Indices of pattern instances that are suppressed. introduced in 26.3

## Limitations

- A pattern cannot be applied directly to another pattern, be it polar, linear or a mirror. For this you need a PartDesign MultiTransform.

Linear Pattern Circular Pattern PartDesign PartDesign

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
