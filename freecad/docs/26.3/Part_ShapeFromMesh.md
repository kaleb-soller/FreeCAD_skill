# Part ShapeFromMesh
<!-- source: https://wiki.freecad.org/Part_ShapeFromMesh | version: 26.3 | category: User_Documentation -->

BoxSelection PointsFromMesh Part

| Part ShapeFromMesh‏‎ |
| Menu location |
|---|
| Part → Shape From Mesh |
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
| Part ConvertToSolid, Part RefineShape, Part PointsFromMesh |
|  |

## Introduction

The **Part ShapeFromMesh** command creates shapes from mesh objects. Mesh objects have limited editing capabilities in FreeCAD, converting them to shapes will allow their use with many more boolean and modification commands.

The inverse operation is Mesh FromPartShape from the Mesh Workbench.

## Usage

1. Analyzing and repairing the mesh object, if needed, should be done before launching this command. Appropriate tools for this task are available in the Mesh Workbench.
2. Select one or more mesh objects.
3. Select the **Part →  Shape From Mesh** option from the menu.
4. The **Shape From Mesh** dialog opens.
5. Optionally check the **Sew Shape** checkbox and specify a tolerance:

  - This option is usually not needed. It is meant for mesh objects that are not watertight and have small gaps between edges.
  - If the option is selected a compound of shells, instead of a compound of faces, is created.
  - The sewing operation may be computationally demanding.

6. Press the OK button.
7. For each selected mesh object a shape is created as a separate new object.
8. Optionally use Part RefineShape on these objects.
9. Optionally turn the final objects into solids with Part MakeSolid.

## Properties

See also: Property View.

The Part ShapeFromMesh command creates Part Feature objects with no additional properties.

## Scripting

Creating a Shape from a Mesh can be done by using the `makeShapeFromMesh` method from a Part TopoShape; you need to specify the source mesh and tolerance, and assign the result to a new Part Feature object.

Notice that the mesh must be recalculated before it is converted to a Shape, otherwise there won't be topology information, and the conversion won't be successful.

```
import FreeCAD as App
import Part

doc = App.ActiveDocument
mesh = doc.addObject("Mesh::Cube", "Mesh")
mesh.recompute()

shape = Part.Shape()
shape.makeShapeFromMesh(mesh.Mesh.Topology, 0.1)

solid = doc.addObject("Part::Feature", "Solid")
solid.Shape = Part.Solid(shape.removeSplitter())
solid.Placement.Base = App.Vector(15, 0, 0)
doc.recompute()

```

## Links

- Edit STL Files In FreeCAD video by AllVisuals4U.

BoxSelection PointsFromMesh Part Part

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
