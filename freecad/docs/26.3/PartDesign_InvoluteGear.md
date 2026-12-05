# PartDesign InvoluteGear
<!-- source: https://wiki.freecad.org/PartDesign_InvoluteGear | version: 26.3 | category: User_Documentation -->

Shape Binder Sprocket PartDesign

| PartDesign InvoluteGear |
| Menu location |
|---|
| Part Design → Involute Gear |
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
| Gear Workbench |
|  |

## Description

The PartDesign Involute Gear tool allows you to create a 2D profile of an involute gear or spline. This 2D profile is fully parametric, and can be padded with the PartDesign Pad or PartDesign AdditiveHelix feature.

For more detailed information see Wikipedia's entries for: Gear and Involute Gear

## Usage

### Create the profile

1. Optionally activate the correct body.
2. Select the **Part Design →  Involute Gear** option from the menu.
3. Set the **Involute Parameters**.
4. Click OK.
5. If there was no active body: drag and drop the gear into a body for the application of further features like padding.

### Create a spur gear

1. Select the gear profile in the Tree View.
2. Press the Pad button.
3. Set the pad's Data**Length** to the desired face width of the gear.
4. Click OK.

### Create a helical gear

1. Select the gear profile in the Tree View.
2. Press the Additive Helix button.
3. Choose as **Axis** the normal of the gear profile, that is **Normal sketch axis**.
4. Choose a **Height-Turns** mode.
5. Set the Data**Height** to the desired face width of the gear.
6. To set the desired helical angle an Expression for the Data**Turns** is required.

  1. Click the blue  icon at the right of the input field.
  2. Enter the following formula: `Height * tan(25°) / (InvoluteGear.NumberOfTeeth * InvoluteGear.Modules * pi)`, where `25°` is an example for the desired helical angle (also known as beta-value) and `InvoluteGear` is the Data**Name** of the profile.
  3. Click OK to close the formula editor.

7. Click OK to close the task panel.

Hint: To make the helical angle an accessible parameter, use a *dynamic property*:

1. Select the profile.
2. In the Property View select the **Add Property** option in the context menu.
3. In the **Add Property** dialog:

  1. Choose `App::PropertyAngle` as Type.
  2. Set `Gear` as Group.
  3. Set `HelicalAngle` as Name (without a space).
  4. Click OK.

4. Now a new property Data**Helical Angle** (space added automatically), with an initial value of `0.0°`, becomes available.
5. Assign the desired helical angle to the new property.
6. In the formula of the Data**Turns** property of the AdditiveHelix, you can now reference `InvoluteGear.HelicalAngle` instead of the hard coded value of e.g. `25°`; again assuming `InvoluteGear` is the Data**Name** of the profile.

### Cut a hub for an involute splined shaft

1. Activate the correct body.
2. Create an internal involute gear profile with the required number of grooves and adapt the values of pressure angle, addendum-, dedendum- and root fillet coefficient. See also the table in Notes below for feasible values. For example:

  - Data**External Gear**: False
  - Data**Number Of Teeth**: 12
  - Data**Pressure Angle**: 37.5°
  - Data**Addendum Coefficient**: 0.45
  - Data**Dedendum Coefficient**: 0.7
  - Data**Root Fillet Coefficient**: 0.3

3. Select the gear profile in the Tree View.
4. Press the Pocket button.
5. Set the pocket's Data**Type** to **Through All**.
6. Check the pocket's Data**Symmetric To Plane** option.
7. Click OK.

## Properties

- Data**Addendum Coefficient**: The height of the tooth from the pitch circle up to its tip, normalized by the module. Default is 1.0 for the standard full-depth system. introduced in 0.21

- Data**Dedendum Coefficient**: The height of the tooth from the pitch circle down to its root, normalized by the module. Default is 1.25 for the standard full-depth system. introduced in 0.21

- Data**External Gear**: True or false.

- Data**High Precision**: True or false.

- Data**Modules**: Pitch diameter divided by the number of teeth. (Note: the correct technical term is "Module", but this name is already used by FreeCAD's internals and thus cannot be used here.)

- Data**Number Of Teeth**: Sets the number of teeth.

- Data**Pressure Angle**: Acute angle between the line of action and a normal to the line connecting the gear centers. Default is 20°. See Involute gear.

- Data**Profile Shift Coefficient**: The distance by which the reference profile is shifted outwards, normalized by the module. Default is zero. Profile shift may be positive or negative. introduced in 0.21

- Data**Root Fillet Coefficient**: The radius of the fillet at the root of the tooth, normalized by the module. Default is 0.38 as defined by the ISO rack. introduced in 0.21

## Notes

- In order for two gears to mesh they need to share the same module and pressure angle. Expressions may help to ensure consistency. Their center distance needs to be `(NumberOfTeeth + OtherGear.NumberOfTeeth) * Modules / 2` (that is in case of the sum profile shift being zero). Subtract the number of teeth in case of an internal gear.

- When using a Sketch to position some gears, they can be represented using their pitch circles and using a tangent constraint between those circles. Their diameters can be set by the following Expression: `SomeGear.NumberOfTeeth * SomeGear.Modules` (assuming no profile shift and "SomeGear" being the Data**Name** of the respective gear profile object).

- When using Sketches to create additional features (cutouts, spokes, …) on a gear, reference circles at the tip or the root of the teeth can help positioning those features. The diameter of the tip circle can be set by the following Expression: `(SomeGear.NumberOfTeeth + 2 * (SomeGear.AddendumCoefficient + SomeGear.ProfileShiftCoefficient)) * SomeGear.Modules` and the root circle respectively by `(SomeGear.NumberOfTeeth - 2 * (SomeGear.DedendumCoefficient - SomeGear.ProfileShiftCoefficient)) * SomeGear.Modules`.

- Profile shifting can be used to prevent undercut on gears with a small number of teeth. Another application is to adjust the center distance of two gears with a given number of teeth and module.

- When visually checking for proper meshing or interferences a much lower value for View**Deviation** is helpful, e.g. 0.05 instead of the default 0.5. Otherwise the representation in the 3D View may be too coarse.

- For standard gears the most common pressure angle is 20°, followed by 14.5°. Other applications, notably splines, use higher angles.

- The standard full-depth system uses an addendum coefficient of 1.0 and a dedendum coefficient of 1.25, resulting in a clearance of 0.25 (the difference between the addendum of the one gear and the dedendum of the other). The actual tooth length is the sum of both coefficients, multiplied by the module.

- Tooth length reduction may be required to prevent undercut or to strengthen the teeth (see stub teeth). For internal gears the addendum (here pointing inwards) may need shortening to avoid certain interferences or non-involute flanks; when indicated in combination with longer teeth of the pinion.

- For splined shafts and hubs ISO 4156 defines the following parameters:

:

| Pressure Angle | 30° (flat root) | 30° (fillet root) | 37.5° | 45° |
|---|---|---|---|---|
| Addendum Coefficient | 0.5 | 0.5 | 0.45 | 0.4 |
| Dedendum Coefficient | 0.75 | 0.9 | 0.7 | 0.6 |
| Root Fillet Coefficient | 0.2 | 0.4 | 0.3 | 0.25 |

## Limitations

- It is currently not possible to adjust the tooth thickness. Tooth and tooth space are distributed equally on the reference circle. One way to still control backlash is to adjust the center distance in a gear pairing. Another is to apply a tiny amount of negative profile shift. Example: For a typical circumferential backlash coefficient of 0.04 increase either the center distance by `(0.04 * Modules / 2) / tan(PressureAngle)` or shift the profile of one gear (preferably the larger one) by a coefficient of `-(0.04 / 2) / tan(PressureAngle))`.

- There is currently no undercut in the generated gear profile. That means gears with a low number of teeth can interfere with the teeth of the mating gear. The lower limit depends on the Data**Pressure Angle** and is around 17 teeth for 20° and 32 for 14.5°. Most practical applications tolerate a missing undercut for gears a little smaller than this theoretical limit though, which assumes mating with a rack and standard tooth length.

## Tutorials

Video: How to make gears in FreeCAD

## Related

- Gear Workbench

Shape Binder Sprocket PartDesign PartDesign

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
