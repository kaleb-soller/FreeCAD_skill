# Surface BlendCurve
<!-- source: https://wiki.freecad.org/Surface_BlendCurve | version: 26.3 | category: User_Documentation -->

CurveOnMesh Surface

| Surface BlendCurve |
| Menu location |
|---|
| Surface → Blend Curve |
| Workbenches |
|---|
| Surface |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.21 |
| See also |
|---|
| *None* |
|  |

## Description

The Surface BlendCurve tool creates a Bezier curve between two edges, with desired continuity.

The base geometry can belong to curves created with the Draft Workbench or the Sketcher Workbench, but can also belong to solid objects such as those created with the Part Workbench.

Surface Blend Curve joining 2 edges with G3 continuity. Orange polygon represent the control points. Curvature comb (from Curves addon) is smooth at contact points.

## Usage

1. Select two edges in the 3D View
2. There are several ways to invoke the tool:

  - Press the Blend Curve button.
  - Select the **Surface →  Blend Curve** option from the menu.

3. Adjust the curve shape in the object's Data properties or introduced in 1.1: double-click on the object and use the task panel.

## Properties

A Surface BlendCurve object is derived from the basic Part Feature (`Part::Feature` class, through the `Part::Spline` subclass), therefore it shares all the latter's properties.

In addition to the properties described in Part Feature, the Surface BlendCurve object has the following properties in the Property View.

### Data

Blend Curve

- Data**Start Edge** (`LinkSub`): First input edge.
- Data**Start Continuity** (`Integer`): Geometric continuity value
- Data**Start Parameter** (`Float`): Normalized parameter along edge; from `0.0`(edge start) to `1.0`(edge end).
- Data**Start Size** (`Float`): Size of the tangent.
- Data**End Edge** (`LinkSub`): Second input edge.
- Data**End Continuity** (`Integer`): Geometric continuity value
- Data**End Parameter** (`Float`): Normalized parameter along edge; from `0.0`(edge start) to `1.0`(edge end).
- Data**End Size** (`Float`): Size of the tangent.

### View

Base

- View**Control Points** (`Bool`): it defaults to `false`; if set to `true`, it will show an overlay with the control points of the curve.

## Scripting

See also: FreeCAD Scripting Basics.

The Blend Curve tool can be used in macros and from the Python Console by adding the `Surface::FeatureBlendCurve` object.

- The edges to be used to define the curve must be assigned as LinkSub to the `StartEdge` and `EndEdge` properties of the object.
- All objects with edges need to be computed before they can be used as input for the properties of the Blend Curve object.

```
import FreeCAD as App
import Draft

doc = App.newDocument()

points1 = [App.Vector(-20, -20, 0), App.Vector(-20, -8, 0), App.Vector(-17, 7, 0), App.Vector(-18, 25, 0)]
obj1 = Draft.make_bspline(points1)

points2 = [App.Vector(60, 26, 0), App.Vector(37, 4, 0), App.Vector(33, -20, 0)]
obj2 = Draft.make_bspline(points2)

doc.recompute()

bcurve = doc.addObject("Surface::FeatureBlendCurve","BlendCurve")
bcurve.StartEdge = (obj1, 'Edge1')
bcurve.EndEdge = (obj2, 'Edge1')
bcurve.EndParameter = 1.00
bcurve.StartSize = -5.00
bcurve.EndSize = -5.00

doc.recompute()

```

CurveOnMesh Surface Surface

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
