# PartDesign Thickness
<!-- source: https://wiki.freecad.org/PartDesign_Thickness | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. This page has to be updated for FreeCAD version 1.1. Draft Defeaturing PartDesign

| PartDesign Thickness |
| Menu location |
|---|
| Part Design → Dress-Up Features → Thickness |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| Part Thickness |
|  |

## Description

The **PartDesign Thickness** tool transforms a solid body into a hollow object with at least one open face, giving to each of its remaining faces a uniform thickness. It adds a **Thickness** object to the document with its corresponding representation in the Tree View.

Base solid (A) → Solid with selected face to be opened (B) → Resulting hollow object (C)

## Usage

### Add a thickness

1. Optionally activate the Body to apply the Thickness to.
2. Select one or more faces of the Body.
3. There are several ways to invoke the tool:

  - Press the Thickness button.
  - Select the **Part Design → Dress-Up Features →  Thickness** option from the menu.

4. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
5. The **Thickness Parameters** task panel opens. See Options for more information.
6. Press the OK button to finish.

: *Remember*:

- Since there must be at least one face for the feature, the last remaining face in the list cannot be removed.

### Edit a thickness

1. Do one of the following:

  - Double-click the Thickness object in the Tree View
  - Right-click the Thickness object in the Tree View and select **Edit Thickness** from the context menu.

2. The **Thickness Parameters** task panel opens. See Options for more information.
3. Press the OK button to finish.

## Options

- **Add face**: Add faces to the selection by pressing the Add face button and selecting more faces.
- **Remove face**: Choose a way to remove faces from the selection:

  - Select one or more faces in the list and press the Del key or right-click the list and select **Remove** from the context menu.
  - Press the Remove face button. All previously selected faces are highlighted in purple. Select each face to be removed.

- **Thickness**: Set the wall thickness either by editing the value or by clicking the up/down arrows.
- **Mode**:

  - **Skin**: Select this option if you want to get an item like a vase, headless but with the bottom.
  - **Pipe**: Not implemented. See this forum topic. 26.3 and above: Not shown in FreeCAD.
  - **Recto Verso**: 1.1 and below: Not implemented. See this forum topic. 26.3 and above: Creates walls centered on the remaining faces by applying half the thickness inward and half outward, then fusing the results. See Pull request #32333.

- **Join Type**:

  - **Arc**: When non-tangential faces are offset, new faces that do not intersect are joined by a fillet with a radius equal to the defined thickness.
  - **Intersection**: When non-tangential faces are offset, new faces that do not intersect are extended to meet at their virtual intersection.

- **Intersection**: When checked, self-intersections in certain models are avoided. This option is not recommended as it relies on an incomplete OpenCASCADE method.
- **Make thickness inwards**: When checked, faces are offset inward. 26.3 and above: Disabled in *Recto Verso* mode, which always applies the thickness equally in both directions.

## Notes

- If thickness goes inwards, the value must be smaller than the smallest height of the Body.
- The tool may fail with complex shapes. Additive Pipe or Additive Loft may work better to create complex shapes.
- Known errors:

  - BRep_API: command not done.
  - BRep_Tool: no parameter on edge.
  - Silently fails.

## Properties

See also: Property View.

A PartDesign Thickness object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Base** (`LinkSub`): Sub-link to the parent feature's list of selected edges and faces.
- Data**Support Transform** (`Bool`): Include the base additive/subtractive shape when used in pattern features. If disabled, only the dressed part of the shape is used for patterning. Default: `false`.
- Data (hidden)**Add Sub Shape** (`PartShape`)
- Data (hidden)**Base Feature** (`Link`): Link to the parent feature.
- Data (hidden)**_ Body** (`LinkHidden`): Link to the parent body.

Part Design

- Data**Refine** (`Bool`): Refine shape (clean up redundant edges) after adding/subtracting. The default value is determined by the **Automatically refine model after sketch-based operation** preference. See PartDesign Preferences.

Thickness

- Data**Value** (`Length`): Thickness value. Default: `1 mm`.
- Data**Mode** (`Enumeration`): Mode. `Skin` (default), `Pipe` or `Recto verso`. 1.1 and below: Only `Skin` is implemented. 26.3 and above: `Recto verso` is also implemented; `Pipe` remains unimplemented and is hidden from the task panel's mode selector.
- Data**Join** (`Enumeration`): Join type. `Arc` (default) or `Intersection`.
- Data**Reversed** (`Bool`): Apply the thickness towards the solids interior. Default: `false`. 26.3 and above: Has no effect in *Recto Verso* mode.
- Data**Intersection** (`Bool`): Enable intersection-handling. Default: `false`.

Draft Defeaturing PartDesign PartDesign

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
