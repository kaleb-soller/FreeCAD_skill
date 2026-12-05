# PartDesign Chamfer
<!-- source: https://wiki.freecad.org/PartDesign_Chamfer | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. This page has to be updated for FreeCAD version 1.1. Fillet Draft PartDesign

| PartDesign Chamfer |
| Menu location |
|---|
| Part Design → Dress-Up Features → Chamfer |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| PartDesign Fillet |
|  |

## Description

The **PartDesign Chamfer** tool creates chamfers on the selected edges of an object. It adds a **Chamfer** object to the document with its corresponding representation in the Tree View.

Cube with chamfers on all edges

## Usage

### Add a chamfer

1. Optionally activate the Body to chamfer.
2. There are several ways to select edges to chamfer:

  - Select one or more edges of the Body individually.
  - Select one or more faces of the Body to select all their edges.
  - Select a feature (usually the last feature) of the Body to select all its edges.

3. For a chain of tangentially connected edges only a single edge needs to be selected, the chamfer will propagate along the chain.
4. There are several ways to invoke the tool:

  - Press the Chamfer button.
  - Select the **Part Design → Dress-Up Features →  Chamfer** option from the menu.

5. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
6. The **Chamfer Parameters** task panel opens. See Options for more information.
7. Press the OK button to finish.

### Edit a chamfer

1. Do one of the following:

  - Double-click the Chamfer object in the Tree View
  - Right-click the Chamfer object in the Tree View and select **Edit Chamfer** from the context menu.

2. The **Chamfer Parameters** task panel opens. See Options for more information.
3. Press the OK button to finish.

## Options

- To add edges do one of the following:

  - Press the Add button to start selecting edges and/or faces in the 3D View.
  - To select all remaining edges do the following:

    1. If required press the Add button.
    2. Use the Ctrl+Shift+A keyboard shortcut, or right-click the list and select **Add All Edges** from the context menu.

- To remove edges do one of the following:

  - Press the Remove button to start deselecting edges and/or faces in the 3D View. Selected elements are highlighted in purple.
  - Select one or more elements in the list and press the Del key, or right-click the list and select **Remove** from the context menu.

- Specify a chamfer **Type**:

  - **Equal distance**: One distance is used to place both chamfer edges.
  - **Two distances**: Two distances are used to place the chamfer edges.
  - **Distance and angle**: A distance is used to place one chamfer edge, the placement of the other chamfer edge is defined by the angle of the chamfer.

- Press the  Flip direction button to flip the direction of the chamfer (deactivated for **Equal distance**).
- Set the **Size** of the chamfer.
- Set the **Size2** of the chamfer (only available if **Two distances** is selected).
- Set the **Angle** of the chamfer (only available if **Distance and angle** is selected).
- Check the **Use all edges** checkbox to select all edges of the previous feature. This deactivates the selection list and the related buttons.

## Notes

- PartDesign Chamfer should not be confused with Part Chamfer. Unless you know what you are doing, Part Chamfer should not be used on a PartDesign Body. See Part and PartDesign.
- Chamfers cannot completely consume the adjacent faces. In practice this means the maximum possible chamfer size(s) depend on the dimensions of the faces. For a 10 mm x 10 mm x 10 mm cube a chamfer size of 10 mm is too large. If a chamfer operation fails you should first try to reduce its size(s).

## Properties

See also: Property View.

A PartDesign Chamfer object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Base** (`LinkSub`): Link to the selected edges and faces of the parent feature. Can be a link to only the parent feature if Data**Use All Edges** is `true`.
- Data**Support Transform** (`Bool`): If `true` the chamfered shape of the additive/subtractive parent feature will be used when the chamfer object is included in a pattern, else only the shape of the chamfer itself will be used. The default is `false`.
- Data (hidden)**Add Sub Shape** (`PartShape`)
- Data (hidden)**Base Feature** (`Link`): Link to the parent feature.
- Data (hidden)**_ Body** (`LinkHidden`): Link to the parent body.

Chamfer

- Data**Chamfer Type** (`Enumeration`): The chamfer type: `Equal distance` (default), `Two distances` or `Distance and Angle`.
- Data**Size** (`QuantityConstraint`): The first chamfer distance. The default is `1 mm`.
- Data**Size2** (`QuantityConstraint`): The second chamfer distance. Only used if Data**Chamfer Type** is `Two distances`. The default is `1 mm`.
- Data**Angle** (`Angle`): The chamfer angle. Only used if Data**Chamfer Type** is `Distance and Angle`. The default is `45 °`.
- Data**Flip Direction** (`Bool`): If `true` the direction of the chamfer is flipped. Not used if Data**Chamfer Type** is `Equal distance`. The default is `false`.
- Data**Use All Edges** (`Bool`): If `true` all edges of the feature are chamfered, and the edges specified by Data**Base** are ignored. The default is `false`.

Part Design

- Data**Refine** (`Bool`): If `true` redundant edges are removed from the result of the operation. The default value is determined by the **Automatically refine model after sketch-based operation** preference. See PartDesign Preferences.

## Known issues

See PartDesign Fillet.

Fillet Draft PartDesign PartDesign

- **Helper tools:** New Body, New Sketch, Attach Sketch, Edit Sketch, Validate Sketch, Check Geometry, Sub-Shape Binder, Clone

---

- **Modeling tools:**

  - **Additive tools:** Pad, Revolution, Additive Loft, Additive Pipe, Additive Helix, Additive Box, Additive Cylinder, Additive Sphere, Additive Cone, Additive Ellipsoid, Additive Torus, Additive Prism, Additive Wedge
  - **Subtractive tools:** Pocket, Hole, Groove, Subtractive Loft, Subtractive Pipe, Subtractive Helix, Subtractive Box, Subtractive Cylinder, Subtractive Sphere, Subtractive Cone, Subtractive Ellipsoid, Subtractive Torus, Subtractive Prism, ‎Subtractive Wedge
  - **Boolean:** Boolean Operation

---

- **Dress-up tools:** Fillet, Chamfer, Draft, Thickness, Defeaturing
- **Transformation tools:** Mirror, Linear Pattern, Polar Pattern, Circular Pattern, Path Pattern, Point Pattern, Multi-Transform, Scale

---

- **Additional tools:** Shape Binder, Involute Gear, Sprocket, Shaft Design Wizard
- **Context menu:** Set Tip, Move Object To…, Move Feature After…, Toggle Suppressed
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
