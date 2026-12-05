# Tutorial for open windows
<!-- source: https://wiki.freecad.org/Tutorial_for_open_windows | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Architecture |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 60 minutes |
| Authors |
|---|
| vocx |
| FreeCAD version |
|---|
| 0.18 or greater |
| Example files |
|---|
| none |
| See also |
|---|
| *None* |
|  |

## Introduction

This tutorial shows how to place Arch Windows and Doors in a building model, how to display them as open in the 3D view, and how to create a 2D drawing (plan and elevation projection) for the model. It uses the Draft Workbench, the Arch Workbench, and the TechDraw Workbench.

Common tools used are: Draft Grid, Draft Snap, Draft Wire, Arch Wall, Arch Window, Arch SectionPlane, and TechDraw ArchView.

See also the following page for some videos on how to work with windows and doors.

- The workbench used to create architectural projects is called Arch

## Setup

1. Open FreeCAD, create a new empty document, and switch to the Arch Workbench.

2. Make sure your units are set correctly in the menu **Edit → Preferences → General → Units**. For example, `MKS (m/kg/s/degree)` is good for dealing with distances in a typical building; moreover, set the number of decimals to `4`, to consider even the smallest fractions of a meter.

3. Use the Draft ToggleGrid button to show a grid with enough resolution. You can change the grid appearance in the menu **Edit → Preferences → Draft → Grid and snapping → Grid**. Set lines at every `50 mm`, with major lines every `20` lines (every meter), and `1000 lines` in total (the grid covers an area of 50 m x 50 m).

4. Zoom out of the 3D view if you are too close to the grid.

Now we are ready to create a simple building with closed walls, two doors and two windows.

## Placing a wall

5. Use the Draft Wire tool to create a closed wire. Go counterclockwise.
: 5.1. First point in (0, 0, 0); in the dialog enter 0 m Enter, 0 m Enter, 0 m Enter.
: 5.2. Second point in (3, 0, 0). Press X to constrain the movement to the X axis; enter the value 3 m Enter.
: 5.3. Third point in (3, 4, 0). Press Y to constrain the movement to the Y axis; enter the value 4 m Enter.
: 5.4. Fourth point in (0, 4, 0). Press X to constrain the movement to the X axis; enter the value - 3 m Enter.
: 5.5. Press O to close the Wire, and close the tool.
: 5.6. In the number pad press 0 to get an axonometric view of the model.
: *Note:* the points can also be defined with the mouse pointer by choosing intersections on the grid, with the help of the Draft Snap toolbar and the Draft Grid method.

6. Select the `DWire` and change the property Data**Make Face** to `false`.

7. Select the `DWire` and click the Arch Wall tool; the Wall is immediately created with a default width (thickness) of 0.2 m, and height of 3 m.
: *Note:* if the property Data**Make Face** of `DWire` is `true`, this step would create a solid block, instead of using only the contour of `DWire`.

Base wire for the wall; it is a closed wire that doesn't make a face

Wall constructed from the wire

## Placing doors and windows

8. Click the Arch Window tool; as preset select `Simple door`, and change the height to 2 m.
: 8.1. Change the snapping to Draft Midpoint, and try selecting the bottom edge of the frontal wall; rotate the standard view as necessary to help you pick the edge and not the wall face; when the midpoint is active, click to place the door.
: 8.2. Click the Arch Window tool again, and place another door, but this time in the midpoint of the rear wall; rotate the standard view as necessary.

Snapping to the midpoint of the bottom edge of the wall to place the door

9. Click the Arch Window tool; as preset select `Open 1-pane`, and change the `Sill height` to 1 m.
: 9.1. Keep the snapping to Draft Midpoint, and try selecting the lower edge of the left side wall; rotate the standard view as necessary to help you pick the edge and not the wall face; when the midpoint is active, click to place the window.
: *Note:* the `Sill height` is the distance from the floor to the lower edge of the element. For doors the `Sill height` is usually 0 m as doors are normally touching the floor; on the other hand, windows have a usual separation of 0.5 m to 1.5 m from the floor.
: 9.2. Click the Arch Window tool again, and place another window, but this time in the midpoint of the right wall; rotate the standard view as necessary. This time make the window's width (length) 1.5 m, and again make the `Sill height` 1 m.

Snapping to the midpoint of the bottom edge of the wall to place the window
: *Note:* the `Sill height` parameter can only be set when initially creating the window with a preset. Once the window is inserted, modify its placement by editing the Data**Position** vector `[x, y, z]` of the underlying Sketcher Sketch.
: 9.3. Move the `Window001` a bit higher. Select the underlying `Sketch003`, and change its Data**Position** from `[3.1 m, 2.0 m, 1.0 m]` to `[3.1 m, 2.0 m, 1.6 m]`. The entire `Window001` should move up. The wall may still show an opening in the previous position; if this happens, right click the `Wall` element, select `Mark to recompute`, and then press Ctrl+R to recompute the model.

Wall built with doors and windows

*Note:* when placing a window or a door with a preset, hover the element over the Arch Wall, and wait for the element to rotate so that it is parallel to that wall. Aim for the bottom edge of the wall, and use the `Sill height` to adjust the distance from the floor. If this is difficult, use the Draft Near snapping mode of the Draft Snap toolbar to insert the element anywhere on the face of the wall, and then adjust its Data**Position** manually as described above. Having many Draft Snap modes active at the same time may cause issues with placing the element, so try with only one option at a time.

*Note 2:* occasionally the window may be placed outside the Arch Wall; as long as the element is parallel to that wall, you should be able to correct the position manually.

## Opening the doors

10. In the tree view select `Sketch` underlying `Door`, and press Space, or change the property View**Visibility** to `true`

11. Double click `Door` in the tree view to start editing it.
: 11.1. Inside the `Window elements` frame there are two panes, `Wires` and `Components`.
: *Note:* with a simple door preset there are two wires, `Wire0` and `Wire1`, and two components, `OuterFrame` and `Door`. A custom designed Arch Door may have more wires and components.
: 11.2. Click on `Door`, and click the Edit button. This shows the properties of the `Door` component like `Name`, `Type`, `Wires`, `Thickness`, `Offset`, `Hinge`, and `Opening mode`.
: 11.3. In the 3D view, select only one vertical edge in the visible sketch of the door, then click the Get selected edge button. The button should change to an edge name, for example, Edge8.
: 11.4. Change the `Opening mode` to Arc 90, or any other option.
: 11.5. Click the +Create/update component button, and then Close to finish editing the door. The sketch may become hidden again.

Dialog to edit a window or a door

Dialog to edit the components that make a window or a door

Vertical edge of sketch selected as hinge for a door

12. Select `Door`, and give the property Data**Opening** a value of 45. The solid panel of the door should open to the inside of the building.

13. Select `Door`, and change the property Data**Symbol Elevation** to `true`; the tip of the created wire indicates which side of the door opens; this is easier to see if the viewport changes to front view. Change the property Data**Symbol Plan** to `true`; a circular arc should indicate the extent of the door's swing; this is easier to see if the viewport changes to top view.

14. Repeat the steps with `Door001` and the underlying `Sketch001` to make the door open 75 degrees to the inside of the building. Also enable the elevation and plan symbols.

Property view of the door to change Opening value, Symbol elevation, Symbol plan, and other options

Door with opening elevation symbol, front view

Door with plan symbol, top view

## Opening the windows

15. In the tree view select `Sketch002` underlying `Window`, and press Space, or change the property View**Visibility** to `true`.

16. Double click `Window` in the tree view to start editing it.
: 16.1. Click on the `InnerFrame` component, and click the Edit button.
: 16.2. In the 3D view, select only one vertical edge of `Sketch002`. The wires representing `OuterFrame` and the `InnerFrame` are very close to each other, so zoom in as close as possible to the sketch to select the appropriate wire. Then click the Get selected edge button. The button should change to an edge name, for example, Edge12.
: *Note:* when there are many solids on the screen that it becomes difficult to select only one edge, switch to wireframe mode to remove the faces of those solid objects, and see only the wires, edges, and contours.
: 16.3. Change the `Opening mode` to `Arc 90 inv`, or any other option.

17. Select `Window`, and give the property Data**Opening** a value of 45. The inner frame containing the transparent glass should open to the inside of the building.

18. Select `Window`, and change the property Data**Symbol Elevation** to `true`; the tip of the created wire indicates which side of the window opens; this is easier to see if the viewport changes to left side view. Change the property Data**Symbol Plan** to `true`; a circular arc should indicate the extent of the window's swing; this is easier to see if the viewport changes to top view.

19. Repeat the steps with `Window001` and the underlying `Sketch003` to make the window open 75 degrees. Also show the elevation and plan symbols. In this case, don't pick a vertical wire of the `InnerFrame` as hinge, but pick the top horizontal wire. This means that this window will open differently from the other window. The elevation symbol will be better seen from a right side view. The plan symbol will be better seen from the front view; however, since the wall is obstructing the view, you can change its View**Transparency** to a value such as 85 to see through it; alternatively you can also change its View**Display Mode** to `Wireframe` to show only its edges.

Horizontal edge of sketch selected as hinge for a window

Elevation and plan symbols for all elements, axonometric view

Elevation and plan symbols for all elements, top view

## Making a floor plan of the building

20. Still in the Arch Workbench, select all components in the tree view, the Arch Wall, the two Arch Windows, and the two Arch Doors, then use the Arch SectionPlane tool to create a `Section` element.

*Note:* change the property Data**Arrow size** of the section plane to a larger value, for example, `200 mm`, so that the direction of the section is clearly visible in the 3D viewport.

Section plane cutting through solid objects, including walls, doors, and windows

21. Change to the TechDraw Workbench and insert a new page with the TechDraw PageDefault tool; a new `Page` object is created, and the view switches to this page. The page inserted is a standard A4 sheet in landscape orientation, with a basic frame around it. Use the TechDraw PageTemplate tool if you need to create a new page using a particular SVG template.

22. Select `Section`, and use the TechDraw ArchView tool to create an `ArchView` object in the page. Most probably the new object won't be visible in the page because it has a very large scale of `1`, that is, 1:1. This means that every meter in the 3D view is shown as a meter in the page view; since the page is only 0.297 m x 0.210 m in size, most features are too big to fit in this page at their natural scale.

23. Select this `ArchView` object, and change the property Data**Scale** to `0.02`, which is equivalent to 1:50, a scale suitable for typical buildings. This means every meter in the 3D view will be shown as 20 mm in the page. The object should appear in the center of the page, and can be moved to a better position on the left side. The two doors should look like they are open, but only the left window should look open. The reason the right window doesn't appear in the projection is that the plane defined by `Section` does not cut through this right window. Section view of the building, A4 sheet, scale 1:50

Section plane cutting through solid objects, including walls, doors, and windows

24. Switch back to the Arch Workbench. In the tree view select all components again, and use the Arch SectionPlane tool to create a second `Section001` element.
: 24.1. Select `Section001` and change the property Data**Position** to `[1.5 m, 2.0 m, 1.8 m]`. This second plane does cut through all Arch objects.
: 24.2. Switch back to the TechDraw Workbench. Select `Section001`, use the TechDraw ArchView tool to create `ArchView001`, and set Data**Scale** to `0.02`. The new view in the TechDraw page now shows all openings in the Arch Wall produced by doors and windows.

*Note:* set Data**All On** to `true` for TechDraw ArchView objects so that all elements cut by the plane are visible in the page, regardless of their visibility state in the 3D viewport. The option Data**Show Fill** can also be set to `true` to draw a shade on the solids that were cut by the section plane.

Section view of the building, with a second plane cut, A4 sheet, scale 1:50

## Making an elevation projection of the building

25. Go back to the Arch Workbench. In the tree view, select all components, the Arch Wall, the two Arch Windows, and the two Arch Doors, then use the Arch SectionPlane tool to create a third `Section002` element.
: 25.1. Rotate `Section002`, so that it cuts vertically through the building. Change the properties Data**Axis** to `[1, 0, 0]`, and Data**Angle** to `90`.
: 25.2. Change the Data**Position** to `[1.5 m, -1 m, 1.5 m]`, so that the plane is in front of the building.

Section planes that cut or look at the building and the solid objects

26. Go back to the TechDraw Workbench, and use the TechDraw ArchView tool on `Section002`; remember to adjust the scale to `0.02` (1:50). Change Data**Rotation** to `-90` to correct the appearance of the projections. Arrange `ArchView002` next to the other views in the page. This third projection looks at the building from the front.

Section view of the building, two top views, and one elevation view, A4 sheet, scale 1:50

## Arch and TechDraw interaction

As of the time of writing of this document (FreeCAD 0.18, November 2018), the TechDraw Workbench can only display in its pages what the Arch Workbench exports as SVG. This means that the appearance of the elements included within the Arch SectionPlane tool, and displayed by the TechDraw ArchView tool, is controlled by the Arch Workbench.

The TechDraw Workbench only has minimal control over how it displays those Arch SectionPlane (`ArchView`) objects. Therefore, bug reports and feature requests related to displaying Arch elements should be filed with both workbenches.

A closer interaction between the workbenches is planed for future versions of FreeCAD. In those versions it is expected that long-standing issues be resolved, such as controlling the characteristics of lines and faces (line width, line color, face color, hatch patterns, and others).

BIM

- **2D Drafting:** New Sketch, Line, Polyline, Rectangle, Arc, Arc From 3 Points, Circle, Ellipse, Polygon, B-Spline, Bézier Curve, Cubic Bézier Curve, Point, Fillet

---

- **3D/BIM:** Site, Building, Level, Space, Wall, Curtain Wall, Column, Beam, Slab, Door, Window, Covering, Pipe, Connector, Stairs, Roof, Panel, Frame, Fence, Truss, Equipment

  - **Reinforcement Tools:** Custom Rebar, Straight Rebar, U-Shape Rebar, L-Shape Rebar, Stirrup, Bent-Shape Rebar, Helical Rebar, Column Reinforcement, Beam Reinforcement, Slab Reinforcement, Footing Reinforcement
  - **Generic 3D Tools:** Profile, Box, Shape Builder, Facebinder, Objects Library, Component, External Reference

---

- **Annotation:** Aligned Dimension, Horizontal Dimension, Vertical Dimension, Text, Leader, Label, Hatch, Axis, Axis System, Grid, Section Plane, 2D Drawing, Section View, Section Cut, New Page, New View

---

- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid, Working Plane Front, Working Plane Top, Working Plane Side, Working Plane

---

- **Modify:** Move, Rotate, Scale, Mirror, Clone, Make Link, Unclone, Copy, Simple Copy, Compound, 2D Offset, Offset, Trimex, Join, Split, Stretch, Draft to Sketch, Edit, Upgrade, Downgrade, Add Component, Remove Component, Array, Path Link Array, Polar Array, Point Link Array, Cut With Plane, Extrude, Extrude Face, Union, Difference, Intersection

---

- **Manage:** BIM Setup, Setup Project, Manage Doors and Windows, Manage IFC Elements, Manage IFC Quantities, Manage IFC Properties, Manage Classification, Manage Layers, Material, Report, Schedule, Survey, Preflight Checks, Annotation Styles

---

- **Utils:** Move to Trash, Working Plane View, Select Group, Set Slope, Working Plane Proxy, Add to Construction Group, Split Mesh, Mesh to Shape, Select Non-Manifold Meshes, Remove Shape From BIM, Close Holes, Merge Walls, Check, Toggle IFC B-Rep Flag, Toggle Subcomponents, IFC Shape Diff, IFC Explorer, New IFC Spreadsheet, Image Plane, Rewire, Glue, Re-Extrude

  - **Panel Tools:** Panel, Panel Cut, Panel Sheet, Nest
  - **Structure Tools:** Structure, Structural System, Multiple Structures
  - **IFC Tools:** IFC Project, IFC File Diff, IFC Expand, Convert to IFC Project, IfcOpenShell Update
  - **Nudge:** Nudge Switch, Nudge Up, Nudge Down, Nudge Left, Nudge Right, Nudge Rotate Left, Nudge Rotate Right, Nudge Extend, Nudge Shrink

---

- **Additional:** Preferences, Fine tuning, Import Export Preferences, IFC, DAE, OBJ, JSON, 3DS, SHP
Draft

- **Drafting:** Line, Polyline, Fillet, Arc, Arc From 3 Points, Circle, Ellipse, Rectangle, Polygon, B-Spline, Cubic Bézier Curve, Bézier Curve, Point, Facebinder, ShapeString, Hatch
- **Annotation:** Text, Dimension, Label, Annotation Styles, Annotation Scale
- **Modification:** Move, Rotate, Scale, Mirror, Offset, Trimex, Stretch, Clone, Array, Polar Array, Circular Array, Path Array, Path Link Array, Point Array, Point Link Array, Twisted Path Array, Twisted Path Link Array, Edit, Highlight Subelements, Join, Split, Upgrade, Downgrade, Convert Wire/B-Spline, Draft to Sketch, Set Slope, Flip Dimension, Shape 2D View, Force 2D View Update

---

- **Draft Tray:** Working Plane, Set Style, Toggle Construction Mode, AutoGroup
- **Snapping:** Snap Lock, Snap Endpoint, Snap Midpoint, Snap Center, Snap Angle, Snap Intersection, Snap Perpendicular, Snap Extension, Snap Parallel, Snap Special, Snap Near, Snap Ortho, Snap Grid, Snap Working Plane, Snap Dimensions, Toggle Grid

---

- **Miscellaneous:** Apply Current Style, New Layer, Manage Layers, New Named Group, SelectGroup, Add to Layer, Add to Group, Add to Construction Group, Toggle Wireframe, Working Plane Proxy, Heal, Show Snap Toolbar
- **Additional:** Constraining, Pattern, Preferences, Import Export Preferences, DXF/DWG, SVG, OCA, DAT
- **Context menu:**

  - **Most objects:** Edit
  - **Layer container:** Add New Layer, Reassign Properties of All Layers, Merge Layer Duplicates
  - **Layer:** Activate Layer, Reassign Properties of Layer, Select Layer Contents
  - **Text and label:** Open Links
  - **Wire:** Flatten
  - **Working plane proxy:** Save Camera View, Save Visibility of Objects

TechDraw

- **Page:** New Page, New Page From Template, Update Template Fields, Redraw Page, Print All Pages, Export Page as SVG, Export Page as DXF

---

- **TechDraw Views:** New View, Broken View, Section View, Complex Section View, Detail View, Projection Group, Clip Group, Insert SVG, Bitmap Image, Share View, Project Shape

---

- **Views From Other Workbenches:** Active View, Draft View, BIM View, Spreadsheet View

---

- **Dimensions:** Dimension, Length Dimension, Horizontal Length Dimension, Vertical Length Dimension, Radius Dimension, Diameter Dimension, Angle Dimension, Angle Dimension From 3 Points, Area Annotation, Horizontal Extent Dimension, Vertical Extent Dimension, Repair Dimension References

---

- **Hatching:** Image Hatch, Geometric Hatch

---

- **Symbols:** Weld Symbol, Surface Finish Symbol, Hole/Shaft Fit

---

- **Stacking:** Stack Top, Stack Bottom, Stack Up, Stack Down

- **Aligning:** Align Vertices/Edge Vertically, Align Vertices/Edge Horizontally

---

- **Attributes/Modifications:** Select Line Attributes, Cascade Spacing and Delta Distance, Change Line Attributes, Extend Line, Shorten Line, Toggle View Lock, Position Section View, Align Horizontal Chain Dimensions, Align Vertical Chain Dimensions, Align Oblique Chain Dimensions, Cascade Horizontal Dimensions, Cascade Vertical Dimensions, Cascade Oblique Dimensions, Area Annotation, Arc Length Annotation, Customize Format Label

- **Centerlines/Threading:** Circle Centerlines, Bolt Circle Centerlines, Cosmetic Thread Hole Side View, Cosmetic Thread Hole Bottom View, Cosmetic Thread Bolt Side View, Cosmetic Thread Bolt Bottom View, Cosmetic Intersection Vertices, Offset Vertex, Cosmetic 1 Point Circle, Cosmetic 2 Point Circle, Cosmetic 3 Point Circle, Cosmetic Arc, Cosmetic Parallel Line, Cosmetic Perpendicular Line

- **Format/Organize Dimensions** Horizontal Chain Dimension, Vertical Chain Dimension, Oblique Chain Dimension, Horizontal Coordinate Dimension, Vertical Coordinate Dimension, Oblique Coordinate Dimension, Horizontal Chamfer Dimension, Vertical Chamfer Dimension, Arc Length Dimension, Insert '⌀' Prefix, Insert '□' Prefix, Insert 'n×' Prefix, Remove Prefix, Increase Decimal Places, Decrease Decimal Places

---

- **Annotations:** Text Annotation, Rich Text Annotation, Balloon Annotation, Axonometric Length Dimension

- **Add Lines:** Leader Line, Centerline on Face, Centerline Between 2 Lines, Centerline Between 2 Points, Cosmetic Line Through 2 points, Edit Line Appearance, Toggle Edge Visibility

- **Add Vertices:** Cosmetic Vertex, Midpoint Vertices, Quadrant Vertices

---

- **Miscellaneous:** Remove Cosmetic Object

---

- **Additional:** Line Groups, Templates, Hatching, Geometric dimensioning and tolerancing, Preferences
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
