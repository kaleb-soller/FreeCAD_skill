# Std Measure
<!-- source: https://wiki.freecad.org/Std_Measure | version: 26.3 | category: User_Documentation -->

AddonMgr MassProperties Std Tools Menu

| Std Measure |
| Menu location |
|---|
| Tools → Measure |
| Workbenches |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| Draft Dimension |
|  |

## Description

The **Std Measure** command gives access to the Unified Measurement Facility. It replaces several previous measurement commands, providing a versatile measurement functionality.

All the measurement types

## Usage

1. Optionally preselect the entities to be measured.
2. There are several ways to invoke the command:

  - Press the Std Measure button.
  - Select the **Tools →  Measure** option from the menu.

3. The **Measurement** task panel opens. See Options for more information.
4. If no geometrical entities were preselected, do one of the following:

  - Select the geometrical entities while leaving the *Mode* as *Auto* so that the mode will be automatically determined based on the selection.
  - Choose a *Mode* other than *Auto* and then select the geometrical entities (clicking on them again will deselect them):

    - *Distance* - the shortest distance between the selected entities, including (introduced in 26.3) curved faces such as cylindrical, spherical, conical and toroidal faces. If circular/arc edges are selected, then the distance between the centers of the circles/arcs is measured,
    - *Distance Free* - distance between two freely selected points (belonging to different entities - edges, faces),
    - *Angle* - angle between the selected entities,
    - *Length* - length of the selected edge,
    - *Position* - coordinates of the selected vertex,
    - *Area* - area of the selected face,
    - *Diameter* - introduced in 26.3: diameter of the selected circular/arc edge, cylindrical/circular face, spherical face or toroidal face,
    - *Radius* - radius of the selected circular/arc edge or (introduced in 26.3) cylindrical/circular face, spherical face or toroidal face,
    - *Center of Mass* - COM of the selected edge, face or solid (only if preselected in the tree).

5. The measurement result will be shown in the *Result* field and on a label displayed in the 3D View. That label will also include an icon indicating the type of measurement. The labels can be customized in the Preferences. They can be moved in the 3D View by dragging them with a cursor.

  - introduced in 26.3: To change the unit of the measurement value displayed in the *Result* field, select the desired unit from the dropdown list next to the *Result* field.

6. Press the Reset button to delete the measurement or the Save button to keep it. Saved measurements are put in a Measurements group in the Tree View.
7. Press Esc or the Close button to finish the command.

## Options

- introduced in 1.1 Press the  button to change the settings:

  - *Auto Save* - if checked, the last measurement is saved when starting a new measurement (holding Shift can temporarily disable this behavior),
  - *Additive Selection* - if checked, clicking on subsequent geometrical entities adds them as selections for the same measurement, otherwise Ctrl must be pressed to do this.

- For the *Distance* and *Distance Free* modes the **Show Delta** checkbox is displayed. If this checkbox is checked, the View**Show Delta** property of the measurement is set to `true` and 3 additional projected measurements are shown in the 3D View.

## Properties

### Data

Measurement

- Data**Element1** (`LinkSub`): First element of the measurement.
- Data**Element2** (`LinkSub`): Second element of the measurement.
- Data**Distance** (`Distance`): Distance between the two elements.
- Data**Distance X** (`Distance`): Distance in the X-direction (only for *Distance* and *Distance Free* measurements).
- Data**Distance Y** (`Distance`): Distance in the Y-direction (idem).
- Data**Distance Z** (`Distance`): Distance in the Z-direction (idem).
- Data (Hidden)**Position1** (`Vector`): Position of the first measured point (read-only).
- Data (Hidden)**Position2** (`Vector`): Position of the second measured point (read-only).

### View

Appearance

- View**Font Size** (`Integer`): Defines the font size for the label of the saved dimension.
- View**Line Color** (`Color`): Defines the color of the dimension lines displayed in 3D View.
- View**Show Delta** (`Bool`): If `true`, projected distance measurements are displayed in 3D View (only for *Distance* and *Distance Free* measurements).
- View**Text Background Color** (`Color`): Defines the background color of the dimension label.
- View**Text Color** (`Color`): Defines the color of the dimension label text and symbol.

## Notes

- This command is the result of a GSoC 2023 project.
- As elsewhere in FreeCAD you must hold down Ctrl to select multiple objects.

AddonMgr MassProperties Std Tools Menu Std Base

- **File:** New Document, Open, Open Recent, Close, Close All, Save, Save As, Save Copy, Save All, Revert, Import, Export,Merge Document, Document Information, Print, Print Preview, Export PDF, Exit

---

- **Edit:**

  - **Miscellaneous:** Undo, Redo, Cut, Copy, Paste, Duplicate Object, Delete, Recompute, Box Selection, Box Element Selection, Select All, Transform, Placement, Align To, Send to Python Console, Properties, Toggle Edit Mode, Edit Mode, Preferences
  - **Create:** New Part, New Group, Variable Set, Annotation Label, Text Document

    - **Datums:** Coordinate System, Datum Plane, Datum Line, Datum Point
    - **Link Actions:** Make Link, Make Sub-Link, Replace With Link, Unlink, Import Link, Import All Links

---

- **View:**

  - **Miscellaneous:** New 3D View, Orthographic View, Perspective View, Fullscreen, Bounding Box, Toggle Axis Cross, Clipping View, Texture Mapping, Toggle Navigation/Edit Mode, Material, Appearance, Random Color, Appearance per Face, Toggle Transparency, Workbench, Status Bar
  - **Standard Views:** Fit All, Fit Selection, Align to Selection, Isometric, Dimetric, Trimetric, Home, Front, Top, Right, Rear, Bottom, Left, Rotate Left, Rotate Right, Store Working View, Recall Working View
  - **Freeze Display:** Save Views, Load Views, Freeze View, Clear Views
  - **Draw Style:** As Is, Points, Wireframe, Hidden Line, No Shading, Shaded, Flat Lines
  - **Stereo:** Stereo Red/Cyan, Stereo Quad Buffer, Stereo Interleaved Rows, Stereo Interleaved Columns, Stereo Off, Issue Camera Position
  - **Zoom:** Zoom In, Zoom Out, Box Zoom
  - **Document Window:** Docked, Undocked, Fullscreen
  - **Visibility:** Toggle Visibility, Show Selection, Hide Selection, Select Visible Objects, Toggle All Objects, Show All Objects, Hide All Objects, Toggle Selectability
  - **Toolbars:** File, Edit, Clipboard, Workbench, Macro, View, Individual Views, Structure, Help, Lock Toolbars
  - **Panels:** Tree View, Property View, Model, Selection View, Python Console, Report View, Tasks, DAG View
  - **Overlay Docked Panel:** Toggle Overlay for All Panels, Toggle Transparent Panels, Toggle Overlay, Toggle Transparent Mode, Bypass Mouse Events in Overlay Panels, Toggle Left, Toggle Right, Toggle Top, Toggle Bottom
  - **Link Navigation:** Go to Linked Object, Go to Deepest Linked Object, Select All Links
  - **Tree View Actions:** Sync View, Sync Selection, Sync Placement, Preselection, Record Selection, Single Document, Multi Document, Collapse/Expand, Initiate Dragging, Go to Selection, Selection Back, Selection Forward

---

- **Tools:** Addon Manager, Measure, Clarify Selection, Quick Measure, Units Converter, Load Image, Save Image, View Turntable, Scene Inspector, Dependency Graph, Export Dependency Graph, Document Utility, Edit Parameters, Customize

---

- **Macro:** Record Macro, Macros, Recent Macros, Execute Macro, Attach to Remote Debugger, Debug Macro, Stop Debugging, Step Over, Step Into, Toggle Breakpoint

---

- **Windows:** Next, Previous, Tile, Cascade, Choose Open Window

---

- **Help:** What's This, Start Page, Users Documentation, FreeCAD Forum, Report an Issue, Restart in Safe Mode, Developers Handbook, Python Modules Documentation, FreeCAD Website, Donate to FreeCAD, About FreeCAD

---

- **Additional:**

  - **Miscellaneous:** Recompute, Link Group, Select All Instances, Toggle Suppressed, Toggle Freeze
  - **Selection Filter:** Vertex Selection, Edge Selection, Face Selection, No Selection Filters
  - **Expression Actions:** Copy Selected, Copy Active Document, Copy All Documents, Paste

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
