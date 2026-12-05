# BIM Covering
<!-- source: https://wiki.freecad.org/BIM_Covering | version: 26.3 | category: User_Documentation -->

Window Pipe BIM

| BIM Covering |
| Menu location |
|---|
| 3D/BIM → Covering |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| CV |
| Introduced in version |
|---|
| 26.3 |
| See also |
|---|
| *None* |
|  |

## Description

The **BIM Covering** tool creates a parametric object representing a surface finish applied to a planar face. Typical use cases include floor tiling, wall cladding, ceiling finishes, roofing, skirting boards, and any other repeating surface material.

Depending on the selected Finish Mode, the object produces either individual 3D tile geometry with real joint gaps, a flat parametric representation, or a technical hatch pattern. All modes update a set of Quantity Take-Off properties on every recompute, making the object useful for material schedules and cost estimation regardless of the level of geometric detail chosen.

The Covering object is semantically equivalent to the IFC `IfcCovering` class. Its Data**PredefinedType** property maps directly to the IFC subtypes (FLOORING, CLADDING, ROOFING, MOLDING, SKIRTINGBOARD, CEILING, WRAPPING), making it suitable for BIM workflows that require IFC export.

- Covering as floor and stair tiles
- Covering as thermal insulation boards

## Usage

### Tool with pre-selection

1. Select one or more faces or objects in the 3D View or the Tree View. Multiple faces across different objects are allowed; the tool will create one Covering per selected item in a single batch operation.
2. There are several ways to invoke the tool:

  - Press the Covering button.
  - Select the **3D/BIM →  Covering** option from the menu.
  - Use the keyboard shortcut: C then V.

3. The task panel opens with the selection already populated. Adjust parameters and press OK.

### Tool without pre-selection

1. Make sure nothing is selected.
2. Invoke the tool as described above.
3. The task panel opens with the Pick button active (indicated by the red recording icon and the label *Picking…*). The 3D View is in selection mode.
4. Click a face or object to select it as the base:

  - Objects can be selected from the Tree View by a single click.
  - To select a specific face from the 3D View, click the object once to select it, then click the face a second time. Clicking an edge on the first or second click will clear the selection rather than adding to it.
  - Hold Ctrl while clicking to accumulate multiple items before confirming.

5. Adjust parameters and press OK to create the Covering(s).

- **Entering Continue mode:** Check the **Continue** mode checkbox (at the bottom of the Geometry panel) to keep the task panel open after each OK, resetting for the next covering. This is useful for applying the same finish settings to many faces one at a time.
- **Exiting Continue mode:** To stop creating coverings while Continue mode is active, press Cancel instead of OK. The last covering already created is not affected. Alternatively, uncheck the **Continue** checkbox before pressing OK to commit the current covering and close the panel normally.

### Edit mode

Double-click an existing Covering object in the Tree View to reopen the task panel in edit mode. All parameters can be changed. To reassign the base face, activate the Pick button and select a new face.

### Undo behavior

The undo behaviour differs between creation modes:

- In single creation mode (no Continue), the entire operation — including the covering object and its base face assignment — is a single undo step.
- In batch creation mode (multiple pre-selected faces), all coverings created in the batch are grouped into a single undo step; undoing it removes all of them at once.
- In Continue mode, each individual OK is its own undo step, so coverings can be undone one at a time.
- In edit mode, the changes made during a session are committed as a single undo step when OK is pressed; pressing Cancel leaves the object unchanged and adds nothing to the undo history.

## Finish modes

The Finish mode controls how the covering geometry is generated and displayed. It can be changed at any time without losing other settings.

All modes except **Hatch Pattern** support texture mapping via the Visuals task panel section.

### Solid Tiles

Individual 3D tiles are generated with real joint gaps between them via boolean subtraction. Each tile is a separate solid extruded to the specified thickness. This mode is the most geometrically accurate and produces the most informative Quantity Take-Off data (including individual tile counts and waste). It is also the least performant. It is best suited for close-up renders, detailed drawings, and material schedules.

**Performance note:** When the tile count exceeds 10,000 or the joint width is less than 0.1 mm, the engine automatically switches to analytical mode: the geometry falls back to a single monolithic solid, while tile counts and areas are still computed mathematically. A warning is printed to the Report View when this occurs. At counts above 100,000, layout lines are also hidden.

### Parametric Pattern

A grid of tile layout lines is drawn on a single flat slab without extruding individual tiles. The slab thickness is controlled by the Tile Thickness parameter. This mode is lighter to display and recompute than Solid Tiles, making it suitable for large-scale views, preliminary layouts, or performance-sensitive models.

### Monolithic

A single continuous surface is produced with no tile subdivisions. The tile dimensions define the texture repeat period only. This mode is intended for seamless or near-seamless materials such as plaster, paint, polished concrete, carpet, or linoleum, where individual unit boundaries are absent or irrelevant.

### Hatch Pattern

A 2D CAD-style hatch pattern is applied to a single flat slab using a standard .PAT pattern file. This mode is intended for technical drawings and plans. A PAT file and pattern name must be specified; FreeCAD's bundled FCPAT.pat is offered as the default. Texture mapping is not available in this mode.

## Options
BIM Covering task panel

The task panel is divided into three collapsible sections that logically group all controls.

### Covering Definition

| Control | Description |
|---|---|
| **Base** | The face or object the covering is applied to. Click Pick to change it interactively. |
| **Mode** | Selects the geometry generation strategy (see Finish Modes above). |
| **Thickness** | Extrusion depth of each tile (or slab thickness in non-Solid modes). |
| **Length** | Tile body length along the U axis. |
| **Width** | Tile body width along the V axis. |
| **Joint width** | Width of the gap between tiles. |
| **Stagger** | Running bond offset: Stacked (None), 1/2, 1/3, 1/4, or Custom. The Custom option enables a free offset input. |
| **Continue** | When checked, pressing OK creates the covering and immediately resets the panel for a new one, without closing the task panel. |

### Layout and Boundaries

| Control | Description |
|---|---|
| **Alignment** | Preset or Custom grid anchor (see Alignment section below). |
| **U offset** | Manual offset of the grid origin along the face U axis. Active only in Custom alignment mode. FreeCAD expressions are supported. |
| **V offset** | Same as above, for V axis. |
| **Rotation** | Rotates the entire tile grid around the face normal. |
| **Border setback** | Shrinks the tiling area inward from the face boundary by the given distance. Useful to keep tiles away from skirting boards or other perimeter elements. |

### Visuals

| Control | Description |
|---|---|
| **Texture image** | An image file mapped continuously onto the covering surface. The file is embedded in the document. |
| **Texture scale** | Multiplier applied to the texture repeat in U and V independently. Values above 1.0 stretch the texture; values below 1.0 compress it. |

## Alignment

The *Alignment* setting controls where the tile grid is anchored relative to the base face boundary.

### Preset alignments

Five presets are available: **Center**, **Top Left**, **Top Right**, **Bottom Left**, **Bottom Right**.

For corner presets, the *named corner of the lead tile* is aligned to the *named corner of the face*. For instance, **Top Right** places the top-right corner of the lead tile flush with the top-right corner of the face. The lead tile is a conceptual anchor, not a physical tile: it's the one used to define the alignment. For **Center**, the center of the lead tile is placed at the center of the face.

Corner names follow the face orientation: on a rotated surface, **Top Right** refers to the top-right corner of the face itself, not of the viewport or the world. Grout joints at the aligned corner extend outward beyond the face boundary. For the Center preset, the center of a single tile is placed at the face center.

### Custom alignment

Selecting *Custom* activates the *U offset* and *V offset* input fields, which shift the grid origin by an arbitrary distance along the face coordinate axes. The offset is measured from the face center. FreeCAD parametric expressions are accepted in both fields, allowing the offset to be driven by a VarSet, spreadsheet cell or a model dimension.

### Interactive

The Interactive button (available in Custom mode) enters an interactive grid placement mode. While active, a tile preview tracks the mouse cursor in the 3D View, anchored at its bottom-left corner.

**Setting the origin:** click any point in the 3D View — typically a vertex of the base face — to set the grid origin at that point. The click ends the interactive session: the U offset, V offset and Rotation fields are updated automatically and the alignment is switched to Custom. To exit without placing, press Esc.

**Rotating the grid:** optionally, before clicking to confirm the origin, press R to rotate the tile wireframe clockwise by one step, or Shift+R to rotate counter-clockwise. The Rotation field updates live with each keypress. The step size defaults to 15° and can be changed by setting View**Pick Rotation Step** in the View tab of the object's properties panel.

If a rotation has been entered manually in the Rotation field before activating Interactive, the wireframe will start at that angle rather than zero. It is not possible to manually enter the rotation in the input field during interactive mode.

### Match working plane

The Match Working Plane button sets the grid origin to the projection of the current FreeCAD working plane origin onto the base face, expressed as a U/V offset. This allows the tile grid to be aligned to a known reference point in the model.

## Texture mapping

Texture images are mapped onto the covering surface using a continuous linear projection with a period equal to `TileLength + JointWidth` in U and `TileWidth + JointWidth` in V. The texture repeats seamlessly across the entire surface with no gaps.

## Quantity take-off

The following properties are computed automatically on every recompute and can be read from the object's Data panel or referenced in a FreeCAD spreadsheet:

| Property | Description |
|---|---|
| Data**Count Full Tiles** | Number of tiles that fit entirely within the face boundary. |
| Data**Count Partial Tiles** | Number of tiles that are cut by the boundary. |
| Data**Hole Areas** | The individual area of each hole in the base face, in mm², sorted by size (largest first). |
| Data**Net Area** | Surface area of the base face (the area to be covered). |
| Data**Gross Area** | Total area of material consumed, including partial tiles ordered as full units. |
| Data**Outer Area** | The area enclosed by the outer boundary of the base face, ignoring any holes. |
| Data**Waste Area** | GrossArea − NetArea: the area of cut-off material that is discarded. |
| Data**Total Joint Length** | Sum of all joint center-line lengths. |
| Data**Perimeter Length** | Perimeter of the base face. |

### Physical vs analytical calculation

When the tile count is within normal limits (up to 10,000 tiles) and the joint width is at least 0.1 mm, quantities are derived from the actual computed geometry (*physical mode*): tile counts are obtained by counting the resulting solids, and areas are measured from their faces. This is the most accurate method.

When the tile count exceeds 10,000, or the joint is too narrow for stable boolean operations (< 0.1 mm), the engine switches to *analytical mode*: the geometry falls back to a single monolithic solid, and counts and areas are computed mathematically from the tile dimensions and face area. The QTO values remain valid and usable in schedules; only the 3D representation is simplified.

At counts above 100,000 (*extreme count* mode), layout lines are additionally hidden to prevent display freezes.

A status message is printed to the Report View whenever the engine falls back from physical to analytical mode.

### Using QTO data in a spreadsheet

To reference a Covering's quantities in a FreeCAD spreadsheet, use the standard expression syntax. For example, to read the net area of a covering named `Covering`:

```
=Covering.NetArea

```

## Known limitations

1. Because Coin3D (FreeCAD's 3D renderer) does not support discontinuous texture mapping, it is not possible to leave the joint region genuinely empty in the texture. As a workaround, the texture origin is shifted by half the joint width, so the tile body is centered within its period and the texture image is centered on the physical tile. Since the joint region cuts off only the outermost border of the texture on each side, this is visually indistinguishable from a true gap for typical joint widths (5–10 mm with 300 mm tiles). For cases where the joint is large relative to the tile — and the cut-off edge is noticeable — the joint appearance can be incorporated directly into the texture image itself, for example by including a grout-coloured border.
2. Texture images will not be present in Covering objects exported in IFC format. This is a limitation of the exporter, not of the Covering object. It is also unclear how well supported this feature is in most IFC viewers.
3. At this time, and unlike other BIM objects, Additions and Subtractions support is not yet implemented.
4. If both the Covering and its base object (e.g. Slab) are moved, the final position of the Covering will not be correct. If a relocation is desired, either the base or the Covering can be moved, but only one at a time. This is a limitation of all BIM objects, but on Covering objects it's easier to select both at the same time, since the base is deliberately not shown as the Covering's child on the Tree View.

## Properties

### Data

An Arch Covering object shares the common properties and behaviors of all Arch Components.

Boundaries

- Data**Border Setback** (`Length`): Inward setback from the face perimeter.

Covering

- Data**Base** (`LinkSub`): The face or object the covering is applied to.
- Data**Finish Mode** (`Enumeration`): Geometry generation strategy: Solid Tiles, Parametric Pattern, Monolithic, or Hatch Pattern.
- Data**Rotation** (`Angle`): Rotation of the tile grid around the face normal (degrees).
- Data**Tile Alignment** (`Enumeration`): Grid anchor preset or Custom.

IFC

- Data**Ifc Type** (`Enumeration`): Fixed to "Covering" for IFC export.

IFC Attributes

- Data**Predefined Type** (`Enumeration`): IFC subtype: FLOORING, CLADDING, ROOFING, MOLDING, SKIRTINGBOARD, CEILING, WRAPPING, or NOTDEFINED.

Pattern

- Data**Pattern File** (`FileIncluded`): Embedded .PAT file for Hatch Pattern mode.
- Data**Pattern Name** (`String`): Name of the pattern within the PAT file.
- Data**Pattern Scale** (`Float`): Scale factor for the hatch pattern.

Quantities

- Data**Count Full Tiles** (`Integer`): Number of uncut tiles.
- Data**Count Partial Tiles** (`Integer`): Number of cut tiles.
- Data**Gross Area** (`Area`): Total material area consumed.
- Data**Hole Areas** (`FloatList`): Sorted list of individual hole areas, largest first, in mm².
- Data**Net Area** (`Area`): Surface area of the base face.
- Data**Outer Area** (`Area`): Total covering area including hole areas.
- Data**Outer Perimeter** (`Length`): Base face perimeter length.
- Data**Total Joint Length** (`Length`): Total joint center-line length.
- Data**Waste Area** (`Area`): Cut-off material area (Gross Area − Net Area).

Tiles

- Data**Alignment Offset** (`Vector`): Grid origin offset from face center (X=U, Y=V).
- Data**Joint Width** (`Length`): Width of the gap between tiles.
- Data**Stagger Custom** (`Length`): Custom running bond offset (active when *Stagger Type* is Custom).
- Data**Stagger Type** (`Enumeration`): Running bond type: Stacked, Half, Third, Quarter, or Custom.
- Data**Tile Length** (`Length`): Tile body length in the U direction.
- Data**Tile Thickness** (`Length`): Tile extrusion depth (or slab thickness).
- Data**Tile Width** (`Length`): Tile body width in the V direction.

Visual

- Data**Texture Image** (`FileIncluded`): Embedded image file for texture mapping.
- Data**Texture Scale** (`Vector`): Texture repeat multiplier (X=U, Y=V).

### View

Standard FreeCAD ViewProvider properties (Visibility, ShapeColor, Transparency, etc.) are inherited from the Arch Component base class.

Interactive

- View**Pick Rotation Step** (`Angle`): The rotation step applied to the tile grid per R / Shift+R keypress during interactive grid placement. Defaults to 15°. Can be set to any positive angle for finer or coarser control.

## Notes

- **Corner alignment and joint bleed:** For the Top Left, Top Right, and Bottom Right presets, the tile body corner sits flush with the face corner and the joint bleeds slightly outside the face boundary. This is intentional and physically correct — grout at a wall or floor edge is cut at the edge, not inset from it.

- **Edge clicks in the 3D View:** When picking a base face interactively, clicking an edge instead of a face surface clears the current selection. If the selection field reverts to *No selection* unexpectedly, or if you are trying to select a base object with no faces (e.g. a Draft Rectangle), either select the object in the Tree View or double-click one of its edges on the 3D View to select the full object.

## Scripting

Covering objects can be created from Python using `Arch.makeCovering()`.

```
import Arch

# Create a covering on a specific face of an object
box = FreeCAD.ActiveDocument.addObject("Part::Box", "Box")
FreeCAD.ActiveDocument.recompute()

covering = Arch.makeCovering((box, ["Face6"]))
covering.TileLength = 300.0   # mm
covering.TileWidth  = 300.0
covering.TileThickness = 10.0
covering.JointWidth = 5.0
covering.TileAlignment = "Center"
covering.FinishMode = "Solid Tiles"

FreeCAD.ActiveDocument.recompute()

```

The `makeCovering` function accepts:

- A single object: `Arch.makeCovering(obj)` — applies to the most visible face.
- A `(object, [face_name])` tuple: `Arch.makeCovering((obj, ["Face6"]))` — applies to a specific face.
- `None`: creates an unbound covering to be configured later.

Window Pipe BIM BIM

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
