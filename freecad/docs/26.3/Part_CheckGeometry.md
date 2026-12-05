# Part CheckGeometry
<!-- source: https://wiki.freecad.org/Part_CheckGeometry | version: 26.3 | category: User_Documentation -->

XOR Defeaturing Part

| Part CheckGeometry‏‎ |
| Menu location |
|---|
| Part → Check Geometry |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Part CheckGeometry** command runs a verification and reports if geometry is a valid solid. The command checks if the Boundary representation (BRep or B-rep) of the model is valid.

## Usage

1. Select a part (beware to select the whole part and not just a face to check for valid solid)
2. There are several ways to invoke the command:

  - Press the Check Geometry button.
  - Select the **Part →  Check Geometry** option from the menu.

3. The **Settings** task panel opens, unless **Skip this settings page** is enabled. See Options for more information. Click Run Check.

Results will be reported in the task panel. If the check produced errors: click in the report on a specific error message and the corresponding geometric object (edge, face, etc.) will be highlighted in the 3D View.

## Options

### Skip this settings page

If ticked, subsequent invocations of the command skip showing the **Settings** task panel.

### Run boolean operation check

If ticked, additionally a Boolean OPerations (BOP) check is performed.

### Single-threaded

Run the geometry check in a single thread. This is slower, but more stable.

### Log errors

If ticked, any errors found are also logged in the Report View.

### Expand shape content

In addition to detecting potential geometry errors, this command shows a range of properties regarding the selected object:

- Checked object
- Shape type
- Number of geometric entities: vertices, edges, wires, faces, shells, solids, compsolids, compounds, total shapes
- Geometric and mass properties:

  - Area
  - Volume
  - Mass
  - Length
  - Center of mass
  - Orientation
  - Symmetry axis
  - Symmetry point
  - Moments
  - First axis of inertia
  - Second axis of inertia
  - Third axis of inertia
  - Radius of gyration
  - Global placement

### Advanced shape content

Show advanced shape content. Changes will take effect next time you use the check geometry command.

### Individual boolean operation checks

The user can choose the type of boolean operation to be checked:

- Bad type
- Self-intersect
- Too small edge
- Nonrecoverable face
- Continuity
- Incompatibility of face
- Incompatibility of vertex
- Incompatibility of edge
- Invalid curve on surface

## Notes

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be checked using this command. For App Links the shape of the linked object is checked. For App Part containers the visible objects within are checked as compounds.
- FreeCAD has no methods to automatically repair geometry. If faults are detected the steps involved to create the model need to be examined and fixed manually.

XOR Defeaturing Part Part

- **Primitives:** Cube, Cylinder, Sphere, Cone, Torus, Tube, Primitive, Shape Builder

---

- **Creation and modification:** New Sketch, Extrude, Revolve, Mirror, Scale, Fillet, Chamfer, Face From Wires, Ruled Surface, Loft, Sweep, Section, Cross-Sections, 3D Offset, 2D Offset, Thickness, Project on Surface, Appearance per Face

---

- **Boolean:** Compound, Explode Compound, Compound Filter, Linear Link Array, Polar Link Array, Circular Link Array, Path Link Array, Point Link Array, Boolean Operation, Cut, Union, Intersection, Connect Shapes, Embed Shapes, Cutout Shape, Boolean Fragments, Slice Apart, Slice to Compound, Boolean XOR, Check Geometry, Defeaturing

---

- **Other tools:** Box Selection, Shape From Mesh, Points From Shape, Convert to Solid, Reverse Shapes, Simple Copy, Transformed Copy, Shape Element Copy, Refine Shape, Set Tolerance, Persistent Section Cut, Attachment

---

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
