# Part JoinConnect
<!-- source: https://wiki.freecad.org/Part_JoinConnect | version: 26.3 | category: User_Documentation -->

Common JoinEmbed Part

| Part JoinConnect |
| Menu location |
|---|
| Part → Join → Connect Shapes |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.16 |
| See also |
|---|
| Part JoinEmbed, Part JoinCutout, Part Boolean, Part Thickness |
|  |

## Description

The **Part JoinConnect** tool connects the interiors of two walled objects (e.g. pipes). It can also join shells and wires.

## Usage

1. Select objects to be connected. The order of selection is not important, since the action of the tool is symmetric. It is enough to select one sub-shape of each object (e.g., faces). You can also select a compound containing all shapes to be connected, e.g. a Draft OrthoArray.
2. There are several ways to invoke the tool:

  - Press the Connect Shapes button.
  - Select the **Part → Join →  Connect Shapes** option from the menu.

3. A Connect parametric object is created. Original objects are hidden, and the result of connecting is shown in the 3D View.

## Properties

Connect

- Data**Objects**: List of objects to be connected. Generally, at least two objects are needed, but a single compound containing the shapes to connect will do as well.
- Data**Refine**: Sets whether to apply Refine operation or not, to the final shape. The default value is determined by a 'Automatically refine model after boolean operation' checkbox in Part/Part Design Preferences.
- Data**Tolerance**: "fuzziness" value. This is an extra tolerance to apply when searching for intersections, in addition to tolerances stored in the input shapes.

## Example

1. Create a pipe by applying thickness to a cylinder:

2. Create another, smaller diameter pipe, and place it so that it pierces the wall of the first pipe:

3. Select the first pipe and the second pipe, and click the 'Connect Shapes' option from the Join tools dropdown toolbar button.

4. Use some cross-section tool (Clipping plane, Arch Section Plane, Arch Cut Plane) to reveal internals. In the picture below, Arch Section Plane is used.

## Algorithm

The algorithms behind Join tools are quite simple, and understanding them is important to use the tools correctly. The algorithm of Connect, in particular, is quite a bit more complex than others, but it's generally enough to think of it as a symmetric variant of Embed algorithm

1. Each object is split into pieces by intersections with other objects. (see Part BooleanFragments)

2. From the pieces of an object, only the largest one is kept; all the rest are thrown away.

3. Intersection pieces that touch at least two objects are added to result. Then, the pieces are joined together to form the result of Connect.

### Notes

- If at step 1 each object remains in one piece, the result of Connect will be equivalent to union of Objects.
- Now, all compounds supplied are exploded prior to connecting. This means that self-intersecting compounds, which are invalid for all other Boolean operations, are valid for Connect. (This may be changed in the future.)
- The "largest" piece is the one that has largest mass. That is, for solids, volumes are compared; for shells and faces, areas are compared, and so on.

## Scripting

The Join tools can by used in macros and from the Python Console by using the following function:

```
BOPTools.JoinFeatures.makeConnect(name)

```

- Creates an empty Connect feature. The 'Objects' property must be assigned explicitly, afterwards.
- Returns the newly created object.

Connect can also be applied to plain shapes, without the need to have a document object, via:

```
Part.BOPTools.JoinAPI.connect(list_of_shapes, tolerance = 0.0)

```

This can be useful for making custom Python scripted features.

Example:

```
import Part
j = Part.BOPTools.JoinFeatures.makeConnect(name= 'Connect')
j.Objects = FreeCADGui.Selection.getSelection()

```

The tool itself is implemented in Python, see /Mod/Part/BOPTools/JoinFeatures.py (Github link) under where FreeCAD is installed.

Common JoinEmbed Part Part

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
