# PartDesign AdditivePipe
<!-- source: https://wiki.freecad.org/PartDesign_AdditivePipe | version: 26.3 | category: User_Documentation -->

Additive Loft Additive Helix PartDesign

| PartDesign AdditivePipe |
| Menu location |
|---|
| Part Design → Additive Features → Additive Pipe |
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
| PartDesign AdditiveLoft, PartDesign SubtractivePipe |
|  |

## Description

The PartDesign Additive Pipe tool creates a solid in the active Body by sweeping one or more sketches (also referred to as cross-sections) along an open or closed path. If the Body already contains features, the additive pipe will be merged to them.

On the left: cross-sections (A) and (B) to be swept along path (C); resulting Additive Pipe on the right.

## Usage

The example image above shows two different cross-section shapes. The text below will describe the procedure with a single shape only. This will achieve a part with the same cross-section along the whole path.

1. Create two separate sketches;

  - one for the path, e.g two lines connected by a curve as in the image above,
  - one for the cross-section shape, e.g. a circle as the first shape in the image above. Instead of a sketch also the face of a 3D object can be used.

2. **Arrange** the two shapes in 3D correctly. It is recommended to place the origin of the cross-section onto the line of the path. The two sketches should in most cases be **orthogonal**. This can be done with the 'Map Mode' function (make both sketches visible with Space. Select the cross-section sketch. Select Properties/DataTab/MapMode. Click the appearing … button at the right side. In the Attachment Dialog select a vertex of the path sketch and select the correct mode to get the two sketches aligned correctly.
3. There are several ways to invoke the tool:

  - Press the Additive Pipe button.
  - Select the **PartDesign → Additive Features →  Additive Pipe** option from the menu.

4. In the **Select Attachment** dialog select a sketch to be used as a cross-section and click OK.

  - Alternatively, a sketch or a face of a 3D object can be selected before starting the tool. You will not get this dialog then.

5. In the **Pipe Parameters** under **Path to Sweep Along**, press the Object button.
6. Select the sketch to be used as a path in the 3D View. In this case, the whole sketch will be used as a path.

  - Alternatively, one or more edges of the sketch can be selected by pressing Add Edge and selecting edges in the 3D View. introduced in 26.3: multiple edges can be selected in the path edge list and removed together. You must select a continuous line with no branches.

7. The other settings should work with the default settings in most cases.
8. Click OK.

To use more than one cross-section, start with the first cross-section sketch as described above. Then under **Section Transformation** set the transformation mode to *Multisection*; press Add Section then select a sketch in the 3D View. Repeat for each additional cross-section.

## Options

See also: PartDesign Examples.

**Corner transition**:

- Transformed
- Right corner
- Rounded corner

**Section Orientation**:

- Standard

  - This keeps the cross-section shape perpendicular to the path. This is the default setting.

- Fixed

  - Orientation set by the first profile and constant throughout. This deactivates the alignment to the path normal vector. That means that the cross-section shape will not rotate with the path. Sweep along a circle to see the effect.

- Frenet

  - Create minimum possible twisting of profile. For more info, see Frenet-Serret Formulas

- Auxiliary

  - Specify secondary path to guide pipe.
  - For each point *P* along the sweep path, there will be a corresponding point *Q* on the auxiliary path.
  - As the profile is swept, it will be transformed such that the *PQ* line is the normal of the sweep path.
  - If *Curvelinear equivalence* is set, then the *Q* points are scaled proportionally along the sweep path, regardless of its length.

- Binormal

  - Specify binormal vector in X, Y and Z

**Section Transformation**:

- Select **Constant** to use a single profile
- Select **Multisection** to use multiple profiles

## Notes

- To better control the shape of the pipe, it is recommended that all cross-sections have the same number of segments. For example, for a pipe between a rectangle and a circle, the circle should be broken down into 4 connected arcs.
- You can pipe from or toward a single vertex from a sketch or the body.
- When you select a vertex as section, it must be the last section of the pipe. Otherwise the pipe body would consist of two solids connected at a single point. This would violates the CAD kernel's definition of a 3D object. You can change the order of the sections by dragging them in the list.
- The path can only be from a single sketch, feature or ShapeBinder. In case you want to sweep along several edges from different sketches, use a SubShapeBinder.
- The path must not contain branches or T-junctions etc. Loops are allowed.
- It can lead to issues if the cross-section is not perpendicular to the path in 3D.
- A cross-section cannot lie on the same plane as the one immediately preceding it.
- The cross-sections must not contain disjoint or crossing loops.
- If the sketch has inner geometry, then the order in which the sketch geometry is created should be the same for all sections. Either start all sections with the inner geometry, or start them all with the outer. Otherwise an invalid pipe will be created where inner and outer walls cross.
- 1.1.4 and below: If you want to use a SubShapeBinder of a sketch as a cross-section/profile, make sure the SubShapeBinder has Data**Make Face** set to `true` and that you selected the face and not the whole object. The Data**Profile** should be `SubShapeBinderName.Face1`, not just `SubShapeBinderName` (source).

## Properties

See also: Property View.

A PartDesign AdditivePipe object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Part Design

See PartDesign Pad.

Side1

- Data**Up To Face** (`LinkSub`): face where feature will end.
- Data**Up To Shape** (`LinkSubList`)

Side2

- Data**Up To Face2** (`LinkSub`): introduced in 1.1
- Data**Up To Shape2** (`LinkSubList`): introduced in 1.1

Sketch Based

- Data**Profile** (`LinkSub`): reference to sketch.
- Data**Midplane** (`Bool`): extrude symmetrically to sketch face.
- Data**Reversed** (`Bool`): reverses extrusion direction.
- Data**Allow Multi Face** (`Bool`): allow multiple faces in profile.

Sweep

- Data**Sections** (`LinkSubList`): lists the sections used.
- Data**Spine** (`LinkSub`): spine (path) to sweep along.
- Data**Spine Tangent** (`Bool`): true or false (default). True extends the spine to include tangent edges.
- Data (Hidden)**Auxiliary Spine** (`LinkSub`): secondary spine (path) to orient the Sweep.
- Data**Auxiliary Spine Tangent** (`Bool`): true or false (default). True extends the auxiliary spine to include tangent edges.
- Data**Auxiliary Curvelinear** (`Bool`): true or false (default). True calculates the normal between equidistant points on both spines.
- Data**Mode** (`Enumeration`): profile mode. Options are *Fixed*, *Frenet*, *Auxiliary* or *Binormal*. See Options.
- Data**Binormal** (`Vector`): binormal vector for corresponding orientation mode.
- Data**Transition** (`Enumeration`): transition mode. Options are *Transformed*, *Right Corner* or *Round Corner*.
- Data**Transformation** (`Enumeration`): *Constant* uses a single cross-section. *Multisection* uses two or more cross-sections. *Linear*, *S-shape* and *Interpolation* are currently not functional.

Additive Loft Additive Helix PartDesign PartDesign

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
