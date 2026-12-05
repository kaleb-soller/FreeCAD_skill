# Sandbox:CoderTonyB/Keyboard Shortcuts
<!-- source: https://wiki.freecad.org/Sandbox%3ACoderTonyB/Keyboard_Shortcuts | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute.

## Introduction

Reference for FreeCAD **default keyboard shortcuts**: how multi-key shortcuts work, where to view and change them, and stock defaults by category (same categories as the **Keyboard** tab in Customize).

Covers **stock FreeCAD introduced in 1.1** (including 1.1.1): core commands and built-in workbenches. Does not cover user macros or third-party addons (SheetMetal, Cables, Assembly3, EM, and similar).

Shortcuts only run for **active** commands (standard menu, active workbench, or a visible toolbar). If you customized keys, or a workbench is not loaded, what you see in the UI wins. Check with **Tools → Customize... → Keyboard**.

See also Interface Customization and Std DlgCustomize.

**Contents**

- Where to view and edit shortcuts

  - Tips

- How multi-key shortcuts work

  - Limits
  - Prefix design (how to remember them)

- Default shortcuts by category

  - File
  - Edit
  - View
  - Tree view
  - Structure
  - Interface
  - Tools
  - Macro
  - Windows
  - Help
  - Sketcher
  - Part
  - Draft
  - BIM
  - Assembly
  - CAM
  - TechDraw
  - Spreadsheet
  - FEM
  - Robot

- Notes
- Related

## Where to view and edit shortcuts

On FreeCAD introduced in 1.1 (including 1.1.1):

1. Select **Tools → Customize...**.
2. Open the **Keyboard** tab.
3. Pick a **Category** (File, Edit, View, Sketcher, ...).
4. The list shows **Icon**, **Command**, **Shortcut** (current), and **Default**.
5. Select a command, click **New shortcut**, press the key or sequence, then Assign.

Later FreeCAD builds that use calendar version numbers may move this UI under Preferences (Preferences Editor). That is not FreeCAD 1.1.1.

### Tips

- Search by command name or by shortcut text. Multi-key sequences: comma and space (`g, l`). Single letters: parentheses (`(c)`).
- **Multi-key sequence delay** is the wait between keys in a sequence (often `300` ms).
- Reset restores one command; Reset All restores all defaults.
- If a shortcut does nothing, switch to the workbench that owns the command or show its toolbar.
- Some bindings are easy to miss, such as workbench switching (W then 1...9 after you order workbenches) and draw-style sequences.

## How multi-key shortcuts work

FreeCAD shortcuts use Qt. Two common forms:

- **Modifier chord:** hold modifiers and press a key, for example Ctrl+S (Save). Same idea as most desktop apps and SolidWorks file/edit chords.
- **Key sequence** (multi-key): press and **release** one key, then press the next before the multi-key delay ends, for example V then F (Fit all). The UI usually shows this as `V, F`.

A sequence is not a chord. Do not hold V and F together: press V, release, then F.

### Limits

- At most **four** key presses in one sequence.
- If you start a sequence and abandon it, the next keys may be ignored until the sequence times out or fails. Press the first key again, or wait for the timeout.
- Letter-only sequences are mostly workbench tools, so they stay out of the way of global Ctrl chords.

### Prefix design (how to remember them)

Default sequences often use a first key as a group label. That is only a naming habit in the defaults, not a separate mode:

| Prefix | Typical meaning | Examples |
|---|---|---|
| V | View | VF fit all; VS fit selection; V1...7 draw styles |
| G | Sketcher geometry | GL line; GC circle; GR rectangle |
| K | Sketcher constraints (less common ones) | KD distance; KA angle |
| Z | Sketcher tools / helpers | ZT offset; ZM move |
| T | Tree view options (global) | T1... sync options; TG go to selection |
| P | CAM / Path tools | PJ job; PP post process |
| Single letters | Frequent sketcher constraints | T tangent; H horizontal; E equal |

Second keys are often mnemonic (L line, C circle), but not always. Some letters are leftovers after better ones were already taken.

From SolidWorks: sketch tools are often one key while a sketch is active. FreeCAD Sketcher more often uses G... for geometry and keeps many constraints as single keys.

## Default shortcuts by category

Tables follow the Customize **Keyboard** columns (Icon / Command / Shortcut), plus a short description and a wiki link when the page exists. On a stock install, **Shortcut** and **Default** match.

| Column | Meaning |
|---|---|
| Command | Icon and link to the command page when available |
| Shortcut | Default shortcut |
| Description | What the command does |

Only stock commands with a non-empty default shortcut and a documentation page are listed. Load the built-in workbench if a shortcut does nothing.

- Missing icon file on the wiki: text link only.
- PartDesign: many tools have no default shortcut; use the toolbar or assign keys yourself.
- Built-in workbenches below may include BIM, Assembly (1.0+), CAM, TechDraw, Spreadsheet, FEM, and Robot.
- Macro menu: stock commands that ship with FreeCAD (for example run the current macro) may appear; user macros do not.
- Built from GuiCommand pages and FreeCAD source accelerators. If your 1.1.1 install differs, trust **Tools → Customize... → Keyboard**.

### File

| Command | Shortcut | Description |
|---|---|---|
| Close Active Window | Ctrl+W | The Std CloseActiveWindow command closes the active window. To close a document all its windows must be closed |
| Export | Ctrl+E | The Std Export command exports selected objects to a different file format. Many file formats are supported and for some formats multiple export options exis |
| Import | Ctrl+Shift+I | The Std Import command imports geometry from a different file format into the active document. Many file formats are supported and for some formats multiple |
| New | Ctrl+N | The Std New command creates a new empty document and makes it the active document |
| Open | Ctrl+O | The Std Open command opens a file. If the file is not a native FreeCAD file (*.FCStd) its geometry will be imported into a new document. See Std Import for m |
| Print | Ctrl+P | The Std Print command is primarily intended to print TechDraw Workbench pages, but can also be used to print what is currently visible in the 3D View |
| Quit | Ctrl+Q | The Std Quit command closes the FreeCAD application and optionally saves modified documents |
| Save | Ctrl+S | The Std Save command saves the active document |

### Edit

| Command | Shortcut | Description |
|---|---|---|
| Copy | Ctrl+C | The Std Copy command copies objects to the Clipboard |
| Cut | Ctrl+X | The Std Cut command is limited: it can only be used for spreadsheet cells. The command copies the contents and properties of cells to the Clipboard and then |
| Delete | Del | The Std Delete command deletes selected objects |
| Paste | Ctrl+V | The Std Paste command pastes objects from the Clipboard into the active document |
| Properties | Alt+Return | The Std Properties command displays the Property View panel. This panel is only available if the Tree View and Property View mode preference is set. |
| Redo | Ctrl+Shift+Z / Ctrl+Y | The Std Redo command reverses the action of the Std Undo command |
| Refresh | Ctrl+Shift+R | The Std Refresh command recomputes selected objects , or the active document if no objects are selected. The command is disabled if no reco |
| Sel Back | SB | The Std SelBack command restores the previous recorded Tree View selection. Note that selections are only recorded if Tree RecordSelection mode is switched on |
| Sel Forward | SF | The Std SelForward command restores the next recorded Tree View selection. Note that selections are only recorded if Tree RecordSelection mode is switched on |
| Select All | Ctrl+A | The Std SelectAll command selects all objects in the active document |
| Send To Python Console | Ctrl+Shift+P | The Std SendToPythonConsole command creates variables in the Python Console referencing a selected object and its selected subshapes, along with some other u |
| Undo | Ctrl+Z | The Std Undo command undoes the last action |

### View

| Command | Shortcut | Description |
|---|---|---|
| Axis Cross | AC | The Std AxisCross command toggles the axis cross in the active 3D View |
| Box Element Selection | Shift+E | The Std BoxElementSelection command selects subelements (faces or edges; faces, edges or vertices) from a user define |
| Box Selection | Shift+B | The Std BoxSelection command selects objects from a user defined rectangular area, a box, in the 3D View. Multiple box selections can be combined by holding |
| Draw Style | V1 - V7 | The Std DrawStyle command can override the effect of the View property **Display Mode** of objects in a 3D View |
| Main Fullscreen | Alt+F11 | The Std MainFullscreen command toggles FreeCAD's main window fullscreen mode |
| Orthographic Camera | VO | The Std OrthographicCamera command switches the camera in the active 3D View to orthographic view mode. In this mode, objects that are further from the camer |
| Perspective Camera | VP | The Std PerspectiveCamera command switches the camera in the active 3D View to perspective view mode. In this mode, objects that are further from the camera |
| Recall Working View | End | The Std RecallWorkingView recalls the active 3D View's stored working view. For more information see Std StoreWorkingView |
| Set Appearance | Ctrl+D | The Std SetAppearance command sets the display properties of selected objects |
| Store Working View | Shift+End | The Std StoreWorkingView command stores the camera settings of the active 3D View in its temporary working view. This view can be recalled with the Std Recal |
| Toggle Navigation | Esc | The Std ToggleNavigation command is intended for certain inspection operations and certain interactive mesh editing operations. These operations are quite 'e |
| Toggle Transparency | VT | The Std ToggleTransparency command toggles the transparency of selected objects between 0% (opaque) and 70% |
| Toggle Visibility | Space | The Std ToggleVisibility command toggles the visibility of selected objects in 3D Views |
| View Bottom | 5 | The Std ViewBottom command points the camera in the active 3D View in the direction of the positive Z-axis |
| View Box Zoom | Ctrl+B | The Std ViewBoxZoom command zooms in on a user defined rectangular area, a box, in the active 3D View |
| View Dock Undock Fullscreen | VDVU | The Docked menu option docks the active 3D View inside the main FreeCAD interface |
| View Fit All | VF | The Std ViewFitAll command zooms and pans the camera so that all visible objects fit inside the active 3D View |
| View Fit Selection | VS | The Std ViewFitSelection command zooms and pans the camera so that all selected objects fit inside the active 3D View. This command is useful if for some rea |
| View Front | 1 | The Std ViewFront command points the camera in the active 3D View in the direction of the positive Y-axis |
| View Fullscreen | F11 | The Std ViewFullscreen command switches 3D Views to and from fullscreen mode. 3D Views are automatically undocked for fullscreen mode |
| View Home | Home | The Std ViewHome command changes the camera in the active 3D View to the default camera orientation. And zooms and pans the camera so that all visible object |
| View Isometric | 0 | The Std ViewIsometric command realigns the camera in the active 3D View to obtain an isometric view. For |
| View Left | 6 | The Std ViewLeft command points the camera in the active 3D View in the direction of the positive X-axis |
| View Rear | 4 | The Std ViewRear command points the camera in the active 3D View in the direction of the negative Y-axis |
| View Right | 3 | The Std ViewRight command points the camera in the active 3D View in the direction of the negative X-axis |
| View Rotate Left | Shift+Left | The Std ViewRotateLeft command rotates the camera in the active 3D View around the view direction in 90-degree increments towards the left (counterclockwise) |
| View Rotate Right | Shift+Right | The Std ViewRotateRight command rotates the camera in the active 3D View around the view direction in 90-degree increments towards the right (clockwise) |
| View Top | 2 | The Std ViewTop command points the camera in the active 3D View in the direction of the negative Z-axis |
| View Zoom In | Ctrl++ | The Std ViewZoomIn command zooms in in the active 3D View |
| View Zoom Out | Ctrl+- | The Std ViewZoomOut command zooms out in the active 3D View |

### Tree view

| Command | Shortcut | Description |
|---|---|---|
| Tree Drag | TD | The Std TreeDrag command initiates a drag operation for selected objects in the Tree View. This command is useful when the objects you want to drag and drop |
| Tree Pre Selection | T4 | The Std TreePreSelection command toggles the Tree View PreSelection mode. If this mode is on, an object that the mouse is over in the Tree View will be pre-s |
| Tree Record Selection | T5 | The Std TreeRecordSelection command toggles the Tree View RecordSelection mode. If this mode is on, each Tree View selection is stored for future use. With t |
| Tree Selection | TG | The Std TreeSelection command scrolls the Tree View to the first created object in a 3D View selection |
| Tree Sync Placement | T3 | The Std TreeSyncPlacement command toggles the Tree View SyncPlacement mode. If this mode is on, the Data property **Placement** of objects is automatically ad |
| Tree Sync Selection | T2 | The Std TreeSyncSelection command toggles the Tree View SyncSelection mode. If this mode is on, selecting an object in a 3D View will automatically expand th |
| Tree Sync View | T1 | The Std TreeSyncView command toggles the Tree View SyncView mode. If this mode is on, selecting an object from a different document in the Tree View automati |

### Structure

| Command | Shortcut | Description |
|---|---|---|
| Link Select Linked | SG | The Std LinkSelectLinked command selects the Data property **Linked Object**, the source object, of an App Link object, a link |
| Link Select Linked Final | SD | The Std LinkSelectLinkedFinal command selects the Data property **Linked Object**, the source object, of an App Link object, a link. But if that source object |

### Interface

| Command | Shortcut | Description |
|---|---|---|
| Dock Overlay All | F4 | The Std DockOverlayAll command toggles the overlay mode on or off for all docked panels simultaneously |
| Dock Overlay Mouse Transparent | TT | The Std DockOverlayMouseTransparent command toggles a global "click-through" mode for all panels currently in the overlay system |
| Dock Overlay Toggle | F3 | The Std DockOverlayToggle command moves a single docked panel into or out of the overlay system. This provides a more fine-grained control over the workspace |
| Dock Overlay Toggle Bottom | Ctrl+Down | The Std DockOverlayToggleBottom command provides a shortcut to quickly show or hide the entire group of panels that are currently in the overlay system on th |
| Dock Overlay Toggle Left | Ctrl+Left | The Std DockOverlayToggleLeft command provides a shortcut to quickly show or hide the entire group of panels that are currently in the overlay system on the |
| Dock Overlay Toggle Right | Ctrl+Right | The Std DockOverlayToggleRight command provides a shortcut to quickly show or hide the entire group of panels that are currently in the overlay system on the |
| Dock Overlay Toggle Top | Ctrl+Up | The Std DockOverlayToggleTop command provides a shortcut to quickly show or hide the entire group of panels that are currently in the overlay system on the t |
| Dock Overlay Toggle Transparent | Shift+F3 | The Std DockOverlayToggleTransparent command toggles the special "transparent active" mode for the single docked panel currently under the mouse cursor |
| Dock Overlay Transparent All | Shift+F4 | The Std DockOverlayTransparentAll command toggles a special "transparent active" mode for all panels currently in the overlay system |
| Toggle Bottom Panels | Ctrl+O | The Std ToggleBottomPanels command toggles the visibility of the bottom panels (usually the Report View and the Python Console) |

### Tools

| Command | Shortcut | Description |
|---|---|---|
| Dlg Preferences | Ctrl+, | The Std DlgPreferences command opens the Preferences Editor |

### Macro

| Command | Shortcut | Description |
|---|---|---|
| Dlg Macro Execute Direct | Ctrl+F6 | The Std DlgMacroExecuteDirect command executes the macro in the current Macro editor window |

### Windows

| Command | Shortcut | Description |
|---|---|---|
| Activate Next Window | Ctrl+Tab | The Std ActivateNextWindow command activates the next window in the Main View Area. The next window is determined by the tabs order in Main View Area |
| Activate Prev Window | Ctrl+Shift+Tab | The Std ActivatePrevWindow command activates the previous window in the Main View Area. The previous window is determined by the tabs order in Main View Area |

### Help

| Command | Shortcut | Description |
|---|---|---|
| Online Help | F1 | The Std OnlineHelp command opens the help documentation. To open the documentation for a specific command, use the Std WhatsThis command |
| Whats This | Shift+F1 | The Std WhatsThis command opens the help documentation for a specific command |

### Sketcher

| Command | Shortcut | Description |
|---|---|---|
| Sketcher Carbon Copy | GW | The Sketcher CarbonCopy tool copies all geometry and constraints from another sketch into the active sketch |
| Sketcher Clone | ZL | The Sketcher Clone command clones the selected sketch elements from one point to another, using the last selected point as reference. If any constraints are |
| Sketcher Close Shape | ZW | This tool can be used to make a selected contour in sketcher closed by making an endpoint of a sketcher element coincident with the endpoint of the sketcher |
| Sketcher Connect Lines | ZJ | Applies Coincident constraints to endpoints with the same coordinates of the selected elements |
| Sketcher Constrain Angle | KA | The Sketcher ConstrainAngle tool fixes the angle between two edges (lines are then treated as infinite, and open curves are virtually extended as well), the |
| Sketcher Constrain Block | KB | The Sketcher ConstrainBlock tool blocks edges in place with a single constraint. It is mainly intended for B-splines, which can be difficult to fully constra |
| Sketcher Constrain Coincident | C | The Sketcher ConstrainCoincident tool creates a coincident constraint between points, or a concentric constraint between circles, arcs and |
| Sketcher Constrain Coincident Unified | C | The Sketcher ConstrainCoincidentUnified tool creates a coincident constraint between points, fixes points on edges or axes (lines are then treated as infinit |
| Sketcher Constrain Diameter | KO | The Sketcher ConstrainDiameter tool fixes the diameter of circles and arcs. It cannot be used for B-spline weight circles |
| Sketcher Constrain Distance | KD | The Sketcher ConstrainDistance tool fixes the length of a line, the distance between two points, the perpendicular distance between a point and a line; or, { |
| Sketcher Constrain Distance X | L | The Sketcher ConstrainDistanceX tool fixes the horizontal distance between two points or the endpoints of a line. If a single point is pre-selected, the dist |
| Sketcher Constrain Distance Y | I | The Sketcher ConstrainDistanceY tool fixes the vertical distance between two points or the endpoints of a line. If a single point is pre-selected, the distan |
| Sketcher Constrain Equal | E | The Sketcher ConstrainEqual tool constrains edges to have an equal length (lines) or curvature (other edges except B-splines). Selected edges must have the s |
| Sketcher Constrain Group | KG | The Sketcher ConstrainGroup tool constrains selected geometry together as a single entity. The position and size of the grouped geometry can be defined by co |
| Sketcher Constrain Hor Ver | A | The Sketcher ConstrainHorVer tool constrains lines or pairs of points to be horizontal (parallel to the horizontal axis of the sketch) or vertical, whichever |
| Sketcher Constrain Horizontal | H | The Sketcher ConstrainHorizontal tool constrains lines or pairs of points to be horizontal (parallel to the horizontal axis of the sketch) |
| Sketcher Constrain Lock | KL | The Sketcher ConstrainLock tool applies horizontal dimension and vertical dimension constraints to points. If a single point is selected the constraints refe |
| Sketcher Constrain Parallel | P | The Sketcher ConstrainParallel tool constrains lines to be parallel |
| Sketcher Constrain Perpendicular | N | The Sketcher ConstrainPerpendicular tool constrains two lines to be perpendicular, or two edges, or an edge and an axis, to be perpendicular at their interse |
| Sketcher Constrain Point On Object | O | The Sketcher ConstrainPointOnObject tool fixes points on edges or axes. Lines are treated as infinite, and open curves are virtually extended as well |
| Sketcher Constrain Radiam | KS | The Sketcher ConstrainRadiam tool fixes the radius of arcs and B-spline weight circles, and the diameter of circles |
| Sketcher Constrain Radius | KR | The Sketcher ConstrainRadius tool fixes the radius of circles, arcs and B-spline weight circles |
| Sketcher Constrain Snells Law | KW | The Sketcher ConstrainSnellsLaw tool constrains two lines to follow the law of refraction of light as it penetrates through an interface where two materials |
| Sketcher Constrain Symmetric | S | The Sketcher ConstrainSymmetric tool constrains two points to be symmetrical around a line or axis, or around a third point |
| Sketcher Constrain Tangent | T | The Sketcher ConstrainTangent tool constrains two edges, or an edge and an axis, to be tangent. Lines are treated as infinite, and open curves are virtually |
| Sketcher Constrain Vertical | V | The Sketcher ConstrainVertical tool constrains lines or pairs of points to be vertical (parallel to the vertical axis of the sketch) |
| Sketcher Copy | ZC | The Sketcher Copy command copies the selected sketch elements from one point to another, using the last selected point as reference. When a copy is made, the |
| Sketcher Create Arc | GA | The Sketcher CreateArc tool creates an arc from its center and its endpoints. : Or optionally from its endpoints and a point along the arc |
| Sketcher Create Arc Of Ellipse | GEA | The Sketcher CreateArcOfEllipse tool creates an elliptical arc |
| Sketcher Create Arc Of Hyperbola | GH | The Sketcher CreateArcOfHyperbola tool creates a hyperbolic arc |
| Sketcher Create Arc Of Parabola | GJ | The Sketcher CreateArcOfParabola tool creates a parabolic arc |
| Sketcher Create Arc Slot | GS2 | The Sketcher CreateArcSlot tool creates an arc slot, a closed polyline consisting of two parallel concentric arcs closed by two semicircles or two radial str |
| Sketcher Create BSpline | GBB | The Sketcher CreateBSpline tool creates a B-spline curve from control points. : Or optionally from knot points |
| Sketcher Create BSpline By Interpolation | GBI | The Sketcher CreateBSplineByInterpolation tool creates a B-spline curve from knot points. : This is the same tool as Sketcher CreateBSpline bu |
| Sketcher Create Chamfer | GFC | The Sketcher CreateChamfer tool creates a chamfer between two non-parallel edges. This is the same tool as Sketcher CreateFillet but with a different initial |
| Sketcher Create Circle | GC | The Sketcher CreateCircle tool creates a circle from its center and a point along the circle. : Or optionally from three points along the circle |
| Sketcher Create Ellipse By Center | GEE | The Sketcher CreateEllipseByCenter tool creates an ellipse by its center, an endpoint of one of its axes, and a point along the ellipse. : Or |
| Sketcher Create Ellipse By3Points | G3E | The Sketcher CreateEllipseBy3Points tool creates an ellipse from the endpoints of one of its axes and a point along the ellipse. : This is the |
| Sketcher Create Fillet | GFF | The Sketcher CreateFillet tool creates a fillet between two non-parallel edges. : The tool can also create a chamfer |
| Sketcher Create Heptagon | GP7 | The Sketcher CreateHeptagon tool creates a heptagon. : This is the same tool as Sketcher CreateRegularPolygon but with the number of sides pre |
| Sketcher Create Hexagon | GP6 | The Sketcher CreateHexagon tool creates a hexagon. : This is the same tool as Sketcher CreateRegularPolygon but with the number of sides prese |
| Sketcher Create Line | GL | The Sketcher CreateLine tool creates a line. : If On-View-Parameters are enabled the tool has three modes |
| Sketcher Create Oblong | GO | The Sketcher CreateOblong tool creates a rounded rectangle. : This is the same tool as Sketcher CreateRectangle but with a different initial m |
| Sketcher Create Octagon | GP8 | The Sketcher CreateOctagon tool creates an octagon. : This is the same tool as Sketcher CreateRegularPolygon but with the number of sides pres |
| Sketcher Create Pentagon | GP5 | The Sketcher CreatePentagon tool creates a pentagon. : This is the same tool as Sketcher CreateRegularPolygon but with the number of sides pre |
| Sketcher Create Periodic BSpline | GBP | The Sketcher CreatePeriodicBSpline tool creates a periodic (closed) B-spline curve from control points. : This is the same tool as Sketcher Cr |
| Sketcher Create Periodic BSpline By Interpolation | GBO | The Sketcher CreatePeriodicBSplineByInterpolation tool creates a periodic (closed) B-spline curve from knot points. : This is the same tool as |
| Sketcher Create Point | GY | The Sketcher CreatePoint tool creates a point |
| Sketcher Create Point Fillet | GFP | The Sketcher CreatePointFillet tool creates a fillet between two non-parallel edges. If two straight edges connected by a Coincident constraint are filleted, |
| Sketcher Create Polyline | GM | The Sketcher CreatePolyline tool creates a series of line and arc segments connected by their endpoints. The tool has several modes |
| Sketcher Create Rectangle | GR | The Sketcher CreateRectangle tool creates a rectangle. : The tool has four modes, two of which can also produce parallelograms. Rounded corner |
| Sketcher Create Rectangle Center | GV | The Sketcher CreateRectangle Center tool creates a centered rectangle. : This is the same tool as Sketcher CreateRectangle but with a differen |
| Sketcher Create Regular Polygon | GPR | The Sketcher CreateRegularPolygon tool creates a regular polygon |
| Sketcher Create Slot | GS | The Sketcher CreateSlot tool creates a slot, a closed polyline consisting of two semicircles connected by two parallel straight lines |
| Sketcher Create Square | GP4 | The Sketcher CreateSquare tool creates a square. : This is the same tool as Sketcher CreateRegularPolygon but with the number of sides preset |
| Sketcher Create Text | GT | The Sketcher CreateText tool creates text geometry controlled by a text constraint |
| Sketcher Create Triangle | GP3 | The Sketcher CreateTriangle tool creates an equilateral triangle. : This is the same tool as Sketcher CreateRegularPolygon but with the number |
| Sketcher Create3Point Arc | G3A | The Sketcher Create3PointArc tool creates an arc from its endpoints and a point along the arc. : This is the same tool as Sketcher CreateArc b |
| Sketcher Create3Point Circle | G3C | The Sketcher Create 3PointCircle tool creates a circle by three points along the circle. : This is the same tool as Sketcher CreateCircle but |
| Sketcher Dimension | D | The Sketcher Dimension tool is the context-sensitive constraint tool of the Sketcher Workbench. Based on the current selection, it offers appropriate dimensi |
| Sketcher Extend | GQ | The Sketcher Extend tool extends or shortens a line or an arc to an arbitrary location, or to a target edge or point |
| Sketcher External | GX | The Sketcher External tool projects edges and/or vertices belonging to objects outside the sketch onto the sketch plane. The projected |
| Sketcher Intersection | GI | The Sketcher Intersection tool intersects faces and/or edges belonging to objects outside the sketch with the sketch plane. The intersected |
| Sketcher Move | ZM | The 16px Sketcher Move command moves the selected sketch elements from one point to another, using the last selected point as reference |
| Sketcher Offset | ZT | The Sketcher Offset tool creates equidistant edges around selected edges |
| Sketcher Projection | GX | The Sketcher Projection tool creates a perpendicular projection of edges and/or vertices belonging to objects outside the sketch onto the s |
| Sketcher Rectangular Array | ZA | The 16px Sketcher Rectangular array command creates an array of selected sketcher elements |
| Sketcher Remove Axes Alignment | ZR | The Sketcher RemoveAxesAlignment tool removes the axes alignment of selected edges by replacing horizontal and vertical constraints with parallel and perpend |
| Sketcher Restore Internal Alignment Geometry | ZI | The Sketcher RestoreInternalAlignmentGeometry tool deletes the internal geometry of elements, or recreates missing internal geometry. The tool does not delet |
| Sketcher Rotate | ZP | The Sketcher Rotate tool rotates or optionally creates rotated copies of selected elements. The total number of elements (including the original) can be set |
| Sketcher Scale | ZPS | The Sketcher Scale tool scales or optionally creates scaled copies of selected elements |
| Sketcher Select Conflicting Constraints | ZPC | The Sketcher SelectConflictingConstraints tool selects the conflicting constraints in the sketch |
| Sketcher Select Constraints | ZK | The Sketcher SelectConstraints tool selects the constraints associated with sketch elements |
| Sketcher Select Elements Associated With Constraints | ZE | The Sketcher SelectElementsAssociatedWithConstraints tool selects the sketch elements associated with constraints |
| Sketcher Select Elements With Do Fs | ZF | The Sketcher SelectElementsWithDoFs tool selects the under-constrained elements in the sketch |
| Sketcher Select Horizontal Axis | ZH | The Sketcher SelectHorizontalAxis tool selects the horizontal axis of the sketch |
| Sketcher Select Origin | ZO | The Sketcher SelectOrigin tool selects the origin of the sketch |
| Sketcher Select Redundant Constraints | ZPR | The Sketcher SelectRedundantConstraints tool selects the redundant constraints in the sketch |
| Sketcher Select Vertical Axis | ZV | The Sketcher SelectVerticalAxis tool selects the vertical axis of the sketch |
| Sketcher Split | GZ | The Sketcher Split tool splits an edge. If the edge is a closed curve (i.e. a circle, an ellipse or a periodic B-spline) it is converted to an open curve (an |
| Sketcher Switch Virtual Space | ZZ | The Sketcher SwitchVirtualSpace tool either (un)hides constraints or switches the visible virtual space |
| Sketcher Symmetry | ZS | The Sketcher Symmetry creates mirrored copies of selected elements |
| Sketcher Toggle Active Constraint | KZ | The Sketcher ToggleActiveConstraint tool activates or deactivates selected constraints. Deactivating constraints allows you to test other geometry arrangemen |
| Sketcher Toggle Construction | GN | The Sketcher ToggleConstruction tool either toggles the geometry creation tools to/from construction mode, or toggles selected geometry to/from construction |
| Sketcher Toggle Driving Constraint | KX | The Sketcher ToggleDrivingConstraint tool either toggles the dimensional constraint creation tools between driving and reference mode, or toggles selected di |
| Sketcher Translate | W | The Sketcher Translate tool moves or optionally creates copies of selected elements. Copies are evenly distributed along one or two directions. A Symmetric o |
| Sketcher Trimming | GT | The Sketcher Trimming tool trims an edge at the nearest intersections with other edges. If the selected edge does not intersect other edges it is deleted |
| Sketcher View Section | QS | The Sketcher ViewSection tool toggles a temporary section plane that hides any objects and parts of objects in front of the sketch plane while the sketch is |
| Sketcher View Sketch | QP | The Sketcher ViewSketch tool aligns the 3D View to the sketch. The view is rotated so that the view direction is perpendicular to the sketch plane, and the X |

### Part

| Command | Shortcut | Description |
|---|---|---|
| Part Select Filter | XSESFSCS | The Part SelectFilter command can be used to restrict selection in the 3D View to vertices, edges or faces, or to remove that restriction |

### Draft

| Command | Shortcut | Description |
|---|---|---|
| Draft Arc | AR | The Draft Arc command creates a circular arc on the current working plane from a center, a radius, a start angle and an aperture angle. The radius and the an |
| Draft Arc 3Points | AT | The Draft Arc 3Points command creates a circular arc on the current working plane from three points that define its circumference. The center and radius are |
| Draft Bez Curve | BZ | The Draft BezCurve command creates a Bézier curve from several points |
| Draft BSpline | BS | The Draft BSpline command creates a B-spline curve from several points |
| Draft Circle | CI | The Draft Circle command creates a circle on the current working plane from a center and a radius. The radius can be defined by picking a point |
| Draft Clone | CL | The Draft Clone command creates linked copies, clones, of selected objects. The shape of a clone is parametric, it will update if its source object changes |
| Draft Dimension | DI | The Draft Dimension command creates a linear dimension, a radial dimension or an angular dimension |
| Draft Downgrade | DN | The Draft Downgrade command downgrades selected objects. The result depends on the number of selected objects and their type. The command can for example dec |
| Draft Edit | DE | The Draft Edit command puts selected objects in Draft Edit mode. In this mode the properties of objects can be edited graphically. Typically nodes can be mov |
| Draft Ellipse | EL | The Draft Ellipse command creates an ellipse on the current working plane from two points defining a rectangle in which the ellipse will fit |
| Draft Facebinder | FF | The Draft Facebinder command creates a surface object from selected faces. A Draft Facebinder is parametric, it will update if you modify its source object(s) |
| Draft Fillet | FI | The Draft Fillet command creates a fillet, a rounded corner, or a chamfer, a straight edge, between two selected edges |
| Draft Hatch | HA | The Draft Hatch command creates hatches on planar faces |
| Draft Join | JO | The Draft Join command joins Draft Lines and Draft Wires into a single wire. This command is the counterpart of the Draft Split command |
| Draft Label | DL | The Draft Label command creates a multi-line text with a 2-segment leader line and an arrow |
| Draft Line | LI | The Draft Line command creates a straight line |
| Draft Mirror | MI | The Draft Mirror command creates mirrored copies, Part Mirror objects, from selected objects. A Part Mirror object is parametric, it will update if its sourc |
| Draft Move | MV | The Draft Move command moves or copies selected objects from one point to another. In subelement mode the command moves selected points and edges, or copies |
| Draft Offset | OS | The Draft Offset command offsets each segment of a selected object over a given distance, or creates an offset copy of the selected object |
| Draft Polygon | PG | The Draft Polygon command creates a regular polygon on the current working plane from a center and a radius. The radius can be defined by picking a point |
| Draft Rectangle | RE | The Draft Rectangle command creates a rectangle on the current working plane from two points |
| Draft Rotate | RO | The Draft Rotate command rotates or copies selected objects around a center point by a given angle. The axis of rotation is perpendicular to the current work |
| Draft Scale | SC | The Draft Scale command scales or copies selected objects around a base point. In subelement mode the command scales selected points and edges of Draft Lines |
| Draft Select Plane | WP | The Draft SelectPlane command defines the current Draft working plane. This is the plane in the 3D View where new Draft objects are created. A working plane |
| Draft Set Style | SS | The Draft SetStyle command sets the default style for new objects |
| Draft Snap Lock | Shift+S | The Draft Snap Lock command enables or disables snapping globally |
| Draft Split | SP | The Draft Split command splits a Draft Line or Draft Wire at a specified point or edge. This command is the counterpart of the Draft Join command |
| Draft Stretch | SH | The Draft Stretch command stretches objects by moving selected points |
| Draft Subelement Highlight | HS | The Draft SubelementHighlight command temporarily highlights selected objects, or the base objects of selected objects. It is intended to be used in conjunct |
| Draft Text | TE | The Draft Text command creates a multi-line text at a given point |
| Draft Toggle Construction Mode | CM | The Draft ToggleConstructionMode command switches Draft construction mode on or off. If construction mode is on new Draft objects are placed in a dedicated g |
| Draft Toggle Display Mode | Shift+Space | The Draft ToggleDisplayMode command switches the View property **Display Mode** of selected objects between **Flat Lines**. |
| Draft Toggle Grid | GR | The Draft ToggleGrid command changes the visibility of the grid |
| Draft Trimex | TR | The Draft Trimex command trims or extends a selected object. Intersections with the edge of another object can be used to determine new endpoints. The comman |
| Draft Upgrade | UP | The Draft Upgrade command upgrades selected objects. The result depends on the number of selected objects and their type. The command can for example fuse el |
| Draft Wire | PL | The Draft Wire command creates a polyline, a sequence of several connected line segments. The command can also be used to join Draft Lines and Draft Wires |

### BIM

| Command | Shortcut | Description |
|---|---|---|
| 2D Drawing | VD | See BIM_DrawingView |
| Arch Axis | AX | The Arch Axis tool allows you to place a series of axes in the current document. The distance and the angle between axes is customizable, as well as the numb |
| Arch Building | BU | The Arch Building is a special type of FreeCAD group object particularly suited for representing a whole building unit. They are mostly used to organize your |
| Arch Curtain Wall | CW | The Arch CurtainWall tool creates a curtain wall by subdividing a base face into quadrangular fac |
| Arch Equipment | EQ | The Arch Equipment tool offers you a simple and convenient way to insert non-structural, standalone elements such as pieces of furniture, hydro-sanitary equi |
| Arch Floor | LV | The Arch Floor tool is a special type of FreeCAD group object that has a couple of additional properties particularly suited for building floors. Particularl |
| Arch Frame | FR | The Arch Frame tool is used to build all kinds of frame objects based on a profile and a layout. The profile is extruded along the edges of the layout, which |
| Arch Ifc Spreadsheet | IS | This tool creates a spreadsheet to store IFC properties of an object |
| Arch Panel | PA | The Arch Panel tool allows you to build all kinds of panel-like elements, typically for panel constructions like the WikiHouse pr |
| Arch Pipe | PI | The Arch Pipe tool allows to create pipes from scratch, or from selected objects. The selected objects must contain a single open wire |
| Arch Pipe Connector | PC | The Arch PipeConnector tool allows to create corner or tee connection between two or three selected Arch Pipes |
| Arch Rebar | RB | The Arch Rebar tool allows you to place reinforcing bars inside Arch Structure objects |
| Arch Roof | RF | The Arch Roof tool allows for the creation of a sloped roof from a selected wire. The created roof object is parametric, keeping its relationship with the ba |
| Arch Section Plane | SP | The Arch SectionPlane tool creates a Section Plane, which defines a section or view plane. It takes its placement according to the current Draft Working Plan |
| Arch Site | SI | The Arch Site is a special object that combines properties of a standard FreeCAD group object and Arch objects. It is particularly suited for representing a |
| Arch Space | SP | The Arch Space tool allows you to define an empty volume, either by basing it on a solid shape, or by defining its boundaries, or a mix of both. If it is bas |
| Arch Stairs | SR | The Arch Stairs tool allows you to build several types of stairs automatically. Straight stairs (with or without a central landing) can be created from scrat |
| Arch Toggle Subs | Ctrl+Space | The Arch ToggleSubs tools toggles the visibility of all the subtractions of an BIM object between visible and hidden |
| Arch Wall | WA | The Arch Wall tool builds a Wall object from scratch or on top of any other shape-based or mesh-based object. A wall can be built without any base object, in |
| Arch Window | WI | The Arch Window tool creates a base object for all kinds of "embeddable" objects, such as windows and doors. It is designed to be either independent, or "hos |
| Axis System | XS | Creates a set of axes. |
| BIM Beam | BM | The BIM Beam tool creates a Beam object, a horizontal structure element, between two points |
| BIM Clone | CL | The BIM Clone tool is a shortcut to the standard Draft Clone tool, but launches a Draft Move command just after cloning, thus allowing you to clone and place |
| BIM Column | CO | The BIM Column tool creates a Column object, a vertical structure element, placed at a specified location |
| BIM Covering | CV | The BIM Covering tool creates a parametric object representing a surface finish applied to a planar face. Typical use cases include floor tiling, wall claddi |
| BIM Dimension Aligned | DI | The BIM DimensionAligned tool creates an aligned dimension, a Dimension object.... |
| BIM Dimension Horizontal | DH | The BIM DimensionHorizontal tool creates an horizontal dimension, a Dimension object.... |
| BIM Dimension Vertical | DV | The BIM DimensionVertical tool creates an vertical dimension, a Dimension object.... |
| BIM Door | DO | The BIM Door tool creates a Window object using door presets |
| BIM Glue | GL | The BIM Glue tool joins multiple selected object into a single non-parametric compound. The tool does not perform a boolean fusion, it simply merges the shap |
| BIM Leader | LE | The BIM Leader tool creates a leader line, a Wire object with an arrow symbol at the last selected point. The tool is supposed to be used in conjunction with |
| BIM Link | LK | The 24px BIM Link command is a shortcut to Std LinkMake, but starts a Draft Move operation immediately after, allowing a link to be created and placed in one |
| BIM Rewire | RW | The BIM Rewire tool takes selected objects and attempts to connect their edges into continuous wires. This is useful when you have fragmented line work that |
| BIM Set WPFront | WP1 | The BIM SetWPFront tool places the working plane on the global XZ-plane (front) |
| BIM Set WPSide | WP3 | The BIM SetWPSide tool places the working plane on the global YZ-plane (side) |
| BIM Set WPTop | WP2 | The BIM SetWPTop tool places the working plane on the global XY-plane (ground) |
| BIM Sketch | SK | The BIM Sketch tool creates a new sketch on the current Working Plane and opens the Sketcher Dialog to edit it |
| BIM Slab | SB | The BIM Slab tool creates a Slab object, a horizontal structure element, from a planar shape. Slabs are specialized Arch Structure objects with their. |
| BIM Text | TE | The BIM Text tool creates a text, either a Text object, in the current 3D View, or an Annotation object on the current TechDraw page |
| BIM WPView | 9 | The BIM WPView tool centers the view on the current working plane |
| Component | CM | See Arch_Component |
| Copy | CP | Copies selected objects to another location. |
| External Reference | EX | See Arch_Reference |
| Grid | AX | See Arch_Grid |
| Material | MA | See BIM_Material |
| Move to Trash | Shift+Del | See BIM_Trash |
| Nest | NE | See Arch_Nest |
| New Page | TP | See BIM_TDPage |
| New View | VI | See BIM_TDView |
| Profile | PF | See Arch_Profile |
| Truss | TU | See Arch_Truss |

### Assembly

| Command | Shortcut | Description |
|---|---|---|
| Assembly Create Assembly | A | The Assembly CreateAssembly tool creates a root assembly (Assembly object) in the current document, or a sub-assembly in a pre-existing active assembly. A do |
| Assembly Create Bom | O | The Assembly CreateBom tool derives a bill of materials (BOM), from a selected assembly, or from the document if no assembly is selected |
| Assembly Create Joint Angle | X | The Assembly CreateJointAngle tool creates an angle joint between two selected parts, fixing the angle between the Z-Axes of selected coordinate systems |
| Assembly Create Joint Ball | B | The Assembly CreateJointBall tool creates a ball joint (spherical joint) between two selected parts at a single point, allowing free rotation around the poin |
| Assembly Create Joint Cylindrical | C | The Assembly CreateJointCylindrical tool creates a cylindrical joint between two selected parts, allowing rotation around a single axis and also a movement a |
| Assembly Create Joint Distance | D | The Assembly CreateJointDistance tool creates a distance joint between two selected parts, fixing the distance between both parts |
| Assembly Create Joint Fixed | F | The Assembly CreateJointFixed tool creates a joint locking two assembly parts together, preventing any relative movement or rotation |
| Assembly Create Joint Parallel | N | The Assembly CreateJointParallel tool creates a parallel joint between two selected parts, setting the Z-Axes of selected coordinate systems parallel |
| Assembly Create Joint Perpendicular | M | The Assembly CreateJointPerpendicular tool creates a perpendicular joint between two selected parts, setting the Z-Axes of selected coordinate systems perpen |
| Assembly Create Joint Rack Pinion | Q | The Assembly CreateJointRackPinion tool creates a rack and pinion joint that couples the translation of a part of a slider joint and the rotation of a part o |
| Assembly Create Joint Revolute | R | The Assembly CreateJointRevolute tool creates a revolute joint (also known as a hinged joint, or hinge in short) allowing rotation around a single axis betwe |
| Assembly Create Joint Screw | W | The Assembly CreateJointScrew tool creates a screw joint (helical joint) that couples the translation of a part of a slider joint and the rotation of a part |
| Assembly Create Joint Slider | S | The Assembly CreateJointSlider tool creates a slider joint (also called a prismatic joint) between two selected parts, allowing a linear movement along a sin |
| Assembly Create Simulation | S | The Assembly CreateSimulation tool creates a simulation of the current assembly |
| Assembly Create View | E | The Assembly CreateView tool creates an exploded views container (Exploded_Views object) in the active Assembly that contains one (default) or more exploded |
| Assembly Insert Link | I | The Assembly InsertLink tool inserts a component into the active assembly. This creates dynamic links (called components here) to parts, bodies, primitives, |
| Assembly Solve Assembly | Z | The Assembly SolveAssembly tool solves the currently active Assembly |
| Assembly Toggle Grounded | G | The Assembly ToggleGrounded tool fixes the position and orientation of a shape in relation to the coordinate system of the Assembly it belongs to |

### CAM

| Command | Shortcut | Description |
|---|---|---|
| CAM Inspect | PI | The CAM Inspect command allows inspection of the internal FreeCAD G-code dialect contents of a CAM Operation object |
| CAM Job | PJ | The CAM Job command creates a new Job object in the active document. The Job object contains the following information: # A list of Tool-Controller definitio |
| CAM Op Active Toggle | PX | The CAM OpActiveToggle command toggles the Data property **Active** of a selected CAM operation |
| CAM Post | PP | The CAM Post command exports the selected CAM Job to a G-code file |
| CAM Sanity | PS | Many CAM users are hobbyists and DIYers. As such, they use their CNC machines to run G-code that they configured and generated themselves. That isn't the cas |
| CAM Select Loop | PL | The CAM SelectLoop command completes a selection of edges that form a loop |
| CAM Simulator | PM | The CAM Simulator command allows Simulation of the CAM Job by sweeping 3D Models of the Tools used in each Operation, along the G-Code paths, subtracting mat |
| CAM Simulator GL | PN | The CAM SimulatorGL command is a new alternative to Legacy CAM Simulator. It's based on low-level OpenGL functions. To eliminate interference with the 3D Vie |
| CAM Tool Bit Dock | PT | The CAM ToolBitDock command opens the Toolbit Selector |

### TechDraw

| Command | Shortcut | Description |
|---|---|---|
| Tech Draw Dimension | D | The TechDraw Dimension tool is the TechDraw equivalent of the Sketcher Dimension tool. It offers contextual dimensioning and thus can replace most of the oth |
| Tech Draw Horizontal Dimension | Shift+H | The TechDraw HorizontalDimension tool adds a horizontal dimension to a View. The dimension may be the horizontal distance between two points or the horizonta |
| Tech Draw Vertical Dimension | Shift+V | The TechDraw VerticalDimension tool adds a vertical dimension to a View. The dimension may be the vertical distance between two points or the vertical length |

### Spreadsheet

| Command | Shortcut | Description |
|---|---|---|
| Spreadsheet Set Alias | Ctrl+Shift+A | The 24px Spreadsheet SetAlias tool opens a dialog to define an alias for a cell. A cell can be referenced by its address (capital column letter + row number, |
| Spreadsheet Style Bold | Ctrl+B | The 24px Spreadsheet StyleBold tool toggles the contents of selected cells to/from bold |
| Spreadsheet Style Italic | Ctrl+I | The 24px Spreadsheet StyleItalic tool toggles the contents of selected cells to/from italic |
| Spreadsheet Style Underline | Ctrl+U | The 24px Spreadsheet StyleUnderline tool toggles the contents of selected cells to/from underlined |

### FEM

| Command | Shortcut | Description |
|---|---|---|
| FEM Analysis | SA | The FEM Analysis command creates an Analysis container to hold all objects of a Finite Element Analysis. This container is mandatory. At least one of the fol |
| FEM Element Geometry1D | CB | ElementGeometry1D is used to define cross sections for beam elements. Currently, the following types of cross sections are available: rectangular, circular a |
| FEM Element Geometry2D | CS | ElementGeometry2D is used to define the thickness of 2D (shell and : plane stress/strain) FEM elements, all or lying on the chosen surface. It |
| FEM Material Solid | MS | Creates a material for solid |
| FEM Post Filter Glyph | FG | Creates glyph (symbol) plots |
| FEM Result Show | RS | The ResultShow command opens the dialog for a FEM results object. A Result object is automatically created when a FEM analysis was performed using either the |
| FEM Results Purge | RP | FEM ResultsPurge deletes all result objects and all result meshes from the active analysis container in the Tree View |
| FEM Solver Calculi X | SC | The Solver CalculiX (new framework) command creates a SolverCalculix object, which uses the same framework as Elmer and Z88 solvers (the code is not visible |
| FEM Solver Calculix Ccxtools | SXSC | Enables usage of the CalculiX solver. It may be used for: # Setting analysis parameters # Selecting working director |
| FEM Solver Control | ST | This command is used to control the FEM solver (write the input file, edit it, and trigger the solver) |
| FEM Solver Elmer | SE | Elmer is an open source multiphysical simulation software mainly developed by CSC - IT Center for Science (CSC). Elmer development |
| FEM Solver Mystran | SM | The SolverMystran command enables usage of the MYSTRAN solver. It may be used for: # Setting analysis parameters. # Selecting worki |
| FEM Solver Run | SR | This command is used to easily trigger the FEM solver. It is a simplified version of the Solver job control which enables more settings |
| FEM Solver Z88 | SZ | The SolverZ88 command enables usage of the Z88 solver. It may be used for: # Setting analysis parameters # S |

### Robot

| Command | Shortcut | Description |
|---|---|---|
| Robot Insert Waypoint | A | The Robot InsertWaypoint command inserts a robot tool position into a trajectory |
| Robot Insert Waypoint Pre | W | The Robot InsertWaypointPre command inserts a preselected position into a trajectory |

## Notes

- Stock FreeCAD introduced in 1.1 defaults only: no user macros, no third-party addons.
- If your install differs, use **Tools → Customize... → Keyboard**.
- Draft and similar tools also have **in-command** keys in the task panel while a tool runs. Those are not the same as global accelerators; see the command page and Draft Preferences.
- Mouse navigation bindings are separate: Mouse navigation.
- PartDesign often has no defaults; assign shortcuts if you want them.

## Related

- Interface Customization
- Preferences Editor (Keyboard)
- Mouse navigation
- Std DlgCustomize
- WikiPages (writing guidelines)
- Sandbox:Keyboard_Shortcuts (older sandbox catalog; not official and may be outdated)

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
