# Surface CurveOnMesh
<!-- source: https://wiki.freecad.org/Surface_CurveOnMesh | version: 26.3 | category: User_Documentation -->

ExtendFace BlendCurve Surface

| Surface CurveOnMesh |
| Menu location |
|---|
| Surface → Curve on Mesh |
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

The Surface CurveOnMesh tool creates approximated spline segments on top of a selected mesh.

If the object is not a Mesh, but a parametric shape or surface, it must first be converted into a mesh using Mesh FromPartShape.

These edges created on top of the mesh may be further used to re-create the surface in a parametric way by using tools such as Surface GeomFillSurface and Surface Sections.

Above left: mesh object with selected points on the surface. Above right: splines created by picking several points on the mesh. Lower left: a parametric surface reconstructed from the approximated splines, using Surface Sections.

## Usage

1. Select a mesh object.
2. There are several ways to invoke the tool:

  - Press the Curve on Mesh button.
  - Select the **Surface →  Curve on Mesh** option from the menu.

3. Press Start.
4. Using the mouse pointer, pick points on the surface of the mesh in the 3D View; pick as many points as necessary to draw a smooth preview line.
5. When enough points have been added, right click on the 3D View to open the context menu, and select **Create**. Depending on how smooth the original mesh is, one spline or multiple splines will be created in the Tree View.
6. Repeat the sequence Start → Pick → **Create**, to add more approximated splines.
7. The new spline will be created, and will appear in the Tree View, immediately after choosing **Create**; the task panel will remain active.
8. Press Close to close the task panel, and terminate the command completely.

After pressing Start, the context menu (right-click) in the 3D View shows various options beside **Create**.

- **Close wire**: if at least three points have been picked, this option will be available to join the last point to the first point with a line.
- **Clear**: it will erase the tentative points that have been picked on the mesh, and will allow you to pick new ones.
- **Cancel**: it will erase the tentative points that have been picked, and will stop the picking operation. Press Start again to pick points once more.

## Options

*(Editor: this information must be verified)*

**Wire** section:

- **Snap tolerances to vertices**: it defaults to `10 px`; it indicates the minimum distance between one point and another when picking with the pointer.
- **Split threshold**: it defaults to `45 deg`; it indicates the angular deviation from one point in the mesh to another point necessary to create a new spline instead of extending the previous spline.

**Spline Approximation**, if it is  checked, it will create spline objects, otherwise, it will create simple straight line objects (polyline).

- **Tolerance to mesh**: it defaults to `0.2`. It is a parameter that takes into account the imperfections of the mesh; the smaller this number the more precise it will consider the mesh, particularly if it is a very fine mesh.
- **Continuity**: it defaults to `C2`. It determines the continuity of the spline; it can be `C0` (touching), `C1` (tangent), `C2` (curvature), and `C3` (acceleration curvature).
- **Maximum curve degree**: it defaults to `5`. It determines the maximum degree of the spline to approximate the surface; it can be a value from `1` to `8`.

## Properties

If  Spline approximation is unchecked, the Curve on mesh tool creates a basic Part Feature.

If  Spline approximation is checked, the Curve on mesh tool creates a Part Spline object (`Part::Spline` class) which is derived from the basic Part Feature (`Part::Feature` class), therefore it shares all the latter's properties.

In addition to the properties described in Part Feature, the Part Spline object has the following properties in the Property View.

### View

Base

- View**Control Points** (`Bool`): it defaults to `false`; if set to `true`, it will show an overlay with the control points of the surface.

ExtendFace BlendCurve Surface Surface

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
