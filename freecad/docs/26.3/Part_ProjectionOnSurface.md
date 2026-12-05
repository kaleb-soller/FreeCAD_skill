# Part ProjectionOnSurface
<!-- source: https://wiki.freecad.org/Part_ProjectionOnSurface | version: 26.3 | category: User_Documentation -->

Thickness Compound Part

| Part ProjectionOnSurface |
| Menu location |
|---|
| Part → Project on Surface |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| *None* |
|  |

## Description

The **Part ProjectionOnSurface** command projects a shape onto a face from another object. It can for example be used to project logos or text objects.

Projection of a logo on a curved surface.

## Usage

1. Make sure you have at least two objects in your document; the "source" object that you wish to project, and the "target" object where the projection will be made.
2. There are several ways to invoke the command:

  - Press the Project on Surface button.
  - Select the **Part →  Project on Surface** option from the menu.

3. The **Projection on Surface** task panel opens.
4. Click on Select Projection Surface, and then click on the "target" surface where the projection will be created.
5. Then click on the specific button to choose the type of subelement that you want to add to your projection object.

  - Add Face: select a source face.
  - Add Wire: select a source edge. The command will extract the entire wire to which the edge belongs. For example, by choosing a single edge of a polygon, it will project the entire polygon.
  - Add Edge: select a source edge. The command will only project the selected edge.
  - Once a button is depressed, pick a subelement in the 3D View. If you wish to deselect it, pick the same element again.
  - When you are satisfied with your selection, press the same Add… button to leave the selection mode.

6. Then click on the specific radio button to choose the type of projection shape to create.

  -  Show all: it will show all types of closed wires and edges on the target surface. If a "face" subelement was selected in the previous step, a preview of a solid object extruded from the projection will be shown, depending on the value of **Extrude height**.
  -  Show faces: it will show a preview of a filled face on the target surface. This will only work if you selected a "face" subelement in the previous step; if you selected a closed "wire", only the edges (no face) will be created as projection; if you selected "edges", only those edges will be created as projection.
  -  Show edges: it will show a preview of the edges on the target surface. This will work whether you added a "face", "wire", or "edge" subelement in the previous step; even if you added a filled "face", only the edges will be created as projection.

7. Press the OK to complete the operation and produce the new projection object.

Notes:

- The projection direction is automatically taken from the camera direction in the 3D View at the moment the command is launched.
- To change the direction, move the camera, and press Get Current Camera Direction.
- Alternatively press the X, Y, or Z buttons to set the projection direction to the main global axes, +X, -X, +Y, -Y, +Z, or -Z.
- However, do notice that changing the projection direction won't automatically update the projection preview; in order to do this, you must re-select the geometry by pressing the Add… buttons and picking the subelements again.

## Options

- **Extrude height**: it is the height of the solid shape that is created by extruding the projected face, from the target surface and along the negative of the projection direction. For example, if the projection direction is along +Y `(0, 1, 0)`, the extrusion will be created in the direction -Y `(0, -1, 0)`. This solid extrusion will only be created if the subelement selected was a closed face, by pressing the Add Face button, and by choosing the  Show all option.
- **Solid depth**: it is the distance that the projection object is moved along the projection direction. Negative values will displace the object in the opposite direction; this allows creating a projection that is offset from the target surface.

## Limitations

Note that any extrusions and offsets are along the projection direction. To create these normal to the surface use the Curves SketchOnSurface or Curves MapOnFace tools from the Curves Workbench.

The projection algorithm sometimes is not able to create a valid projection face. If this happens a solid extrusion won't be able to be created either.

If this happens:

- Check if your source face is valid; try running the Part CheckGeometry command for clues.
- Check if the projection direction is valid. Can the source face be realistically projected onto the target surface? Would a straight projection hit the surface? Adjust the camera so that the source face is in front of the target surface, and try again.
- Try to use the  Show edges option. Are the edges projected correctly? Try to create a face with the edges by hand.

## Properties

See also: Property View.

A Part ProjectOnSurface is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Projection

- Data**Mode** (`Enumeration`): The option are: `All`, `Faces` or `Edges`.
- Data**Height** (`Length`): Extrusion distance opposite to projection direction.
- Data**Offset** (`Distance`): Offset along projection direction.
- Data**Direction** (`Direction`): Normalized vector in the direction of projection.
- Data**Support Face** (`LinkSub`): Link to projection surface.
- Data**Projection** (`LinkSubList`): Projected object(s).

## Scripting

An example script, projecting a hexagonal wire onto a cylindrical face, then offsetting and extruding the result, is shown below.

```
#project a hexagonal face onto the surface of a cylinder

import Part

doc = App.ActiveDocument

poly = doc.addObject("Part::RegularPolygon", "RegularPolygon")
poly.Polygon = 6
poly.Circumradius = 2
poly.Placement = App.Placement(App.Vector(0, -10, 5), App.Rotation(App.Vector(1, 0, 0), 90))
face = doc.addObject("Part::Face", "Face")
face.Sources = (poly, )

cyl = App.ActiveDocument.addObject("Part::Cylinder", "Cylinder")
cyl.Radius = 5
cyl.Height = 10

proj = doc.addObject("Part::ProjectOnSurface", "Projection")
proj.SupportFace = (cyl, u"Face1")
proj.Direction = (0, 1, 0)
proj.Mode = u"All"
proj.Projection = (face, u"Face1")
proj.Height = 1  # opposite to projection direction
proj.Offset = -2  # along projection direction

doc.recompute()

```

## Links

- Forum thread: Project faces onto bent surface

Thickness Compound Part Part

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
