# Surface Filling
<!-- source: https://wiki.freecad.org/Surface_Filling | version: 26.3 | category: User_Documentation -->

GeomFillSurface Surface

| Surface Filling |
| Menu location |
|---|
| Surface → Filling |
| Workbenches |
|---|
| Surface |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| *None* |
|  |

## Description

The Surface Filling tool creates a surface from a series of connected boundary edges. The curvature of the surface can be additionally controlled by non-boundary edges and vertices, and a support surface.

The base geometry can belong to curves created with the Draft Workbench or the Sketcher Workbench, but can also belong to solid objects such as those created with the Part Workbench or the PartDesign Workbench.

Two filled surfaces delimited by four edges located on the XY-plane. The surface on the right is additionally controlled by a non-boundary edge.

## Usage

1. There are several ways to invoke the tool:

  - Press the Filling button.
  - Select the **Surface →  Filling** option from the menu.

2. The **Boundaries** task panel opens. See Options.
3. Select two or more edges in the 3D View:

  - There is no need to press the Add Edge button in the **Boundaries** section at this time.
  - The edges must be selected in consecutive order.
  - The edges must be connected, but the complete boundary need not be closed.
  - The complete boundary should not self-intersect.
  - For a 360° circular boundary two semicircular edges can be selected.

4. A preview of the final shape will be shown once enough valid geometry has been selected.
5. Optionally select a **Support Surface**. See Example.
6. Optionally select one or more **Edge Constraints**.
7. Optionally select one or more **Vertex Constraints**.
8. Press OK button.

## Options

- In the **Boundaries** section a support surface and boundary edges can specified:

  - Press the Support Surface button and select a face in the 3D View to add a support surface.

    - Click the  icon to remove the support surface.

  - Press the Add Edge button once to start selecting boundary edges in the 3D View.
  - There are several ways to deselect boundary edges:

    - Press the Remove Edge button once to start deselecting edges in the 3D View.
    - Select an edge in the list and press Delete.
    - Right-click an edge in the list and select **Remove** from the context menu.

- In the **Edge Constraints** section non-boundary edges can be specified:

  - The selection options are similar to those for boundary edges.

- In the **Vertex Constraints** section non-boundary vertices can be specified:

  - The selection options are similar to those for boundary edges.

- Press Esc or the Cancel button to abort the operation.

## Example

The **Support surface** acts as an additional constraint for the surface. The following simple example will give you an idea how this works:

1. In the Part Workbench create a cylinder and set its Data**Angle** to `180°`.
2. Switch to the Surface Workbench and press the Filling button.
3. Select the two semi-circular edges and the two straight edges that connect them.
4. The result matches the four boundary edges, but the inner shape is quite different from the cylindrical face.
5. Edit the Surface object and for the **Support Surface** select the cylindrical face.
6. The modified shape matches the cylindrical face much more closely.

## Properties

A Surface Filling object (`Surface::Filling` class) is derived from the basic Part Feature (`Part::Feature` class, through the `Part::Spline` subclass), therefore it shares all the latter's properties.

In addition to the properties described in Part Feature, the Surface Filling object has the following properties in the Property View.

### Data

Filling

- Data**Boundary Edges** (`LinkSubList`): boundary edges; C0 is required for edges without a corresponding face.
- Data**Boundary Faces** (`StringList`):
- Data**Boundary Order** (`IntegerList`): order of constraint on boundary faces; `0`, `1`, and `2` are possible.
- Data**Unbound Edges** (`LinkSubList`): unbound constraint edges; C0 is required for edges without a corresponding face.
- Data**Unbound Faces** (`StringList`):
- Data**Unbound Order** (`IntegerList`): order of constraint on unbound faces; `0`, `1`, and `2` are possible.
- Data**Free Faces** (`LinkSubList`): free constraint on a face.
- Data**Free Order** (`IntegerList`): order of constraint on free faces.
- Data**Points** (`LinkSubList`): constraint points on surface.
- Data**Initial Face** (`LinkSub`): initial surface to use.
- Data**Degree** (`Integer`): starting degree, it defaults to `3`.
- Data**Points On Curve** (`Integer`): number of points on an edge for constraint.
- Data**Iterations** (`Integer`): number of iterations, it defaults to `2`.
- Data**Anisotropy** (`Bool`): it defaults to `false`.
- Data**Tolerance2d** (`Float`): 2D tolerance, it defaults to `0.0`.
- Data**Tolerance3d** (`Float`): 3D tolerance, it defaults to `0.0`.
- Data**Tol Angular** (`Float`): G1 tolerance, it defaults to `0.01`.
- Data**Tol Curvature** (`Float`): G2 tolerance, it defaults to `0.10`.
- Data**Maximum Degree** (`Integer`): maximum curve degree, it defaults to `8`.
- Data**Maximum Segments** (`Integer`): maximum number of segments, it defaults to `9`.

### View

Base

- View**Control Points** (`Bool`): it defaults to `false`; if set to `true`, it will show an overlay with the control points of the surface.

## Scripting

See also: FreeCAD Scripting Basics.

The Surface Filling tool can be used in macros and from the Python Console by adding the `Surface::Filling` object.

- The edges to be used to define the surface must be assigned as a LinkSubList to the `BoundaryEdges` property of the object.
- Auxiliary edges and vertices must be assigned as a LinkSubLists to the `UnboundEdges` and `Points` properties of the object.
- All objects with edges need to be computed before they can be used as input for the properties of the Filling object.

```
import FreeCAD as App
import Draft

doc = App.newDocument()

a = App.Vector(-20, -20, 0)
b = App.Vector(-18, 25, 0)
c = App.Vector(60, 26, 0)
d = App.Vector(33, -20, 0)

points1 = [a, App.Vector(-20, -8, 0), App.Vector(-17, 7, 0), b]
obj1 = Draft.make_bspline(points1)

points2 = [b, App.Vector(0, 25, 0), c]
obj2 = Draft.make_bspline(points2)

points3 = [c, App.Vector(37, 4, 0), d]
obj3 = Draft.make_bspline(points3)

points4 = [d, App.Vector(-2, -18, 0), a]
obj4 = Draft.make_bspline(points4)
doc.recompute()

surf = doc.addObject("Surface::Filling", "Surface")
surf.BoundaryEdges = [(obj1, "Edge1"),
                      (obj2, "Edge1"),
                      (obj3, "Edge1"),
                      (obj4, "Edge1")]
doc.recompute()

# ---------------------------------------------------------
points_spl = [App.Vector(-10, 0, 2),
              App.Vector(4, 0, 7),
              App.Vector(18, 0, -5),
              App.Vector(25, 0, 0),
              App.Vector(30, 0, 0)]
aux_edge = Draft.make_bspline(points_spl)
doc.recompute()

surf.UnboundEdges = [(aux_edge, "Edge1")]
doc.recompute()

# ---------------------------------------------------------
aux_v1 = Draft.make_line(App.Vector(-13, -12, 5),
                         App.Vector(-13, -12, -5))
aux_v2 = Draft.make_line(App.Vector(-3, 18, 5),
                         App.Vector(-3, 18, -5))
doc.recompute()

surf.Points = [(aux_v1, "Vertex2"),
               (aux_v2, "Vertex1")]
doc.recompute()

```

GeomFillSurface Surface Surface

- **Tools:** Filling, Fill Boundary Curves, Sections, Extend Face, Curve on Mesh, Blend Curve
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
