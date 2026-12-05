# PartDesign SubtractivePipe
<!-- source: https://wiki.freecad.org/PartDesign_SubtractivePipe | version: 26.3 | category: User_Documentation -->

Subtractive Loft Subtractive Helix PartDesign

| PartDesign SubtractivePipe |
| Menu location |
|---|
| Part Design → Substractive Features → Subtractive Pipe |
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
| PartDesign AdditivePipe, PartDesign SubtractiveLoft |
|  |

## Description

The PartDesign Subtractive Pipe tool creates a subtractive solid in the active Body by sweeping one or more sketches (also referred to as cross-sections) along an open or closed path. Its shape is then subtracted from the existing solid. SubtractivePipe is often used in connection with Part Helix and PartDesign ShapeBinder to create a thread; see the Thread for Screw Tutorial for details.

## Usage

1. There are several ways to invoke the tool:

  - Press the Subtractive Pipe button.
  - Select the **PartDesign → Substractive Features →  Subtractive Pipe** option from the menu.

2. In the **Select Attachment** dialog, select a sketch to be used as first cross-section and click OK.

  - Alternatively, a sketch or a face of a 3D object can be selected before starting the tool. You will not get this dialog then.

3. In the **Pipe Parameters** under **Profile**, press the Object button.
4. Select the sketch to be used as path in the 3D View:

  - Alternatively, one or more edges of the body can be selected by pressing Add Edge and selecting edges in the 3D View. introduced in 26.3: multiple edges can be selected in the path edge list and removed together. You must select a continuous line with no branches.

5. To use more than one cross-section, under **Section Transformation** set the Transform mode to *Multisection*; press Add Section then select a sketch in the 3D View. Repeat for each additional cross-section.
6. Set options if needed and click OK.

## Options

See also: PartDesign Examples.

**Corner transition**:

- Transformed
- Right corner
- Rounded corner

**Section Orientation**:

- Standard

  - This keeps the cross section shape perpendicular to the path. This is the default setting.

- Fixed

  - Orientation set by first profile and constant throughout. This deactivates the alignment to the path normal vector. That means that the cross-section shape will not rotate with the path. Sweep along a circle to see the effect.

- Frenet

  - Create minimum possible twisting of profile. For more info, see Frenet-Serret Formulas

- Auxiliary

  - Specify secondary path to guide pipe.
  - For each point *P* along the sweep path, there will be a corresponding point *Q* on the auxiliary path.
  - As the profile is swept, it will be transformed such that the *PQ* line is the normal of the sweep path.
  - If *Curvelinear equivalence* is set, then the *Q* points are scaled proportionally along the sweep path, regardless of is length.

- Binormal

  - Specify binormal vector in X, Y and Z

**Section Transformation**:

- Select **Constant** to use a single profile
- Select **Multisection** to use multiple profiles
- **Operation**: sets the boolean operation used to combine the pipe with the base solid. introduced in 26.3
- **Subtraction** (default): the pipe removes the swept volume from the base solid, as in previous versions.
- **Common**: the pipe keeps only the volume shared between the swept shape and the base solid, discarding everything else.

## Notes

- To better control the shape of the pipe, it is recommended that all cross-sections have the same number of segments. For example, for a pipe between a rectangle and a circle, the circle should be broken down into 4 connected arcs.
- You can pipe from or toward a single vertex from a sketch or the body.
- When you select a vertex as section, it must in most cases be the last section of the pipe. You can change the order of the sections by dragging them in the list.
- The path can only be from a single sketch, feature or ShapeBinder. In case you want to sweep along several edges from different sketches, use a SubShapeBinder.
- The path must not contain branches or T-junctions etc. Loops are allowed.
- It can lead to issues if the cross-section is not perpendicular to the path in 3D.
- A cross-section cannot lie on the same plane as the one immediately preceding it.
- The cross-sections must not contain disjoint or crossing loops.
- If the sketch has inner geometry, then the order in which the sketch geometry is created should be the same for all sections. Either start all sections with the inner geometry, or start them all with the outer. Otherwise an invalid pipe will be created where inner and outer walls cross.
- The error message "A fatal error occurred when making the pipe" may indicate one of these requirements has not been met.

## Properties

- Data**Label**: name given to the operation, this name can be changed at convenience.
- Data**Refine**: true or false. If set to true, cleans the solid from residual edges left by features. See Part RefineShape for more details.
- Data**Operation** (`Enumeration`): sets the boolean operation used to combine the feature with the base solid (Subtraction, Common), see Options. introduced in 26.3
- Data**Sections**: lists the sections used.
- Data**Spine Tangent**: true or false (default). True extends the path to include tangent edges.
- Data**Auxiliary Spine Tangent**: true or false (default). True extends the auxiliary path to include tangent edges.
- Data**Auxiliary Curvelinear**: true or false (default). True calculates normal between equidistant points on both spines.
- Data**Mode**: profile mode. See Options.
- Data**Binormal**: binormal vector for corresponding orientation mode.
- Data**Transition**: transition mode. Options are *Transformed*, *Right Corner* or *Round Corner*.
- Data**Transformation**: *Constant* uses a single cross-section. *Multisection* uses two or more cross-sections. *Linear*, *S-shape* and *Interpolation* are currently not functional.

Subtractive Loft Subtractive Helix PartDesign PartDesign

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
