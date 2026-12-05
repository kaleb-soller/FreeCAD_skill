# PartDesign Fillet
<!-- source: https://wiki.freecad.org/PartDesign_Fillet | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute. This page has to be updated for FreeCAD version 1.1. Boolean Operation Chamfer PartDesign

| PartDesign Fillet |
| Menu location |
|---|
| Part Design → Dress-Up Features → Fillet |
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
| PartDesign Chamfer |
|  |

## Description

The **PartDesign Fillet** tool creates fillets (rounds) on the selected edges of an object. It adds a **Fillet** object to the document with its corresponding representation in the Tree View.

Cube with fillets on all edges

## Usage

### Add a fillet

1. Optionally activate the Body to fillet.
2. There are several ways to select edges to fillet:

  - Select one or more edges of the Body individually.
  - Select one or more faces of the Body to select all their edges.
  - Select a feature (usually the last feature) of the Body to select all its edges.

3. For a chain of tangentially connected edges only a single edge needs to be selected, the fillet will propagate along the chain.
4. There are several ways to invoke the tool:

  - Press the Fillet button.
  - Select the **Part Design → Dress-Up Features →  Fillet** option from the menu.

5. If there is no active Body, and there are two or more Bodies in the document, the **Active Body Required** dialog will open and prompt you to activate one. If there is a single Body it will be activated automatically.
6. The **Fillet Parameters** task panel opens. See Options for more information.
7. Press the OK button to finish.

### Edit a fillet

1. Do one of the following:

  - Double-click the Fillet object in the Tree View
  - Right-click the Fillet object in the Tree View and select **Edit Fillet** from the context menu.

2. The **Fillet Parameters** task panel opens.See Options for more information.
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

- Set the **Radius** of the fillet.
- Check the **Use all edges** checkbox to select all edges of the previous feature. This deactivates the selection list and the related buttons.

## Notes

- PartDesign Fillet should not be confused with Part Fillet. Unless you know what you are doing, Part Fillet should not be used on a PartDesign Body. See Part and PartDesign.
- Fillets cannot completely consume the adjacent faces. In practice this means the maximum possible fillet radius depends on the dimensions of the faces and their angle. For a 10 mm x 10 mm x 10 mm cube a fillet radius of 10 mm is too large. If a fillet operation fails you should first try to reduce its radius.

## Properties

See also: Property View.

A PartDesign Fillet object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Base

- Data**Base** (`LinkSub`): Link to the selected edges and faces of the parent feature. Can be a link to only the parent feature if Data**Use All Edges** is `true`.
- Data**Support Transform** (`Bool`): If `true` the filleted shape of the additive/subtractive parent feature will be used when the fillet object is included in a pattern, else only the shape of the fillet itself will be used. The default is `false`.
- Data (hidden)**Add Sub Shape** (`PartShape`)
- Data (hidden)**Base Feature** (`Link`): Link to the parent feature.
- Data (hidden)**_ Body** (`LinkHidden`): Link to the parent body.

Fillet

- Data**Radius** (`QuantityConstraint`): The fillet radius. The default is `1 mm`.
- Data**Use All Edges** (`Bool`): If `true` all edges of the feature are filleted, and the edges specified by Data**Base** are ignored. The default is `false`.

Part Design

- Data**Refine** (`Bool`): If `true` redundant edges are removed from the result of the operation. The default value is determined by the **Automatically refine model after sketch-based operation** preference. See PartDesign Preferences.

## Known issues

Fillets, chamfers, and other features that operate on solid bodies depend on the underlying OpenCASCADE Technology (OCCT) kernel that FreeCAD uses. The OCCT kernel occasionally has difficulty handling coincident sharp edges, where two faces meet. If this is the case FreeCAD may crash without an explanation.

If run from the terminal, FreeCAD may output a log like this after a crash:

```
#1  0x7fff63d660ba in BRep_Tool::Curve(TopoDS_Edge const&, TopLoc_Location&, double&, double&) from /usr/lib/x86_64-linux-gnu/libTKBRep.so.7+0x2a
#2  0x7fff63d69546 in BRep_Tool::Curve(TopoDS_Edge const&, double&, double&) from /usr/lib/x86_64-linux-gnu/libTKBRep.so.7+0x46
#3  0x7fff71f4fef5 in ChFi3d_Builder::PerformIntersectionAtEnd(int) from /usr/lib/x86_64-linux-gnu/libTKFillet.so.7+0x3b05
#4  0x7fff71f58307 in ChFi3d_Builder::PerformOneCorner(int, bool) from /usr/lib/x86_64-linux-gnu/libTKFillet.so.7+0x1097
#5  0x7fff71ef6218 in ChFi3d_Builder::PerformFilletOnVertex(int) from /usr/lib/x86_64-linux-gnu/libTKFillet.so.7+0x4e8
#6  0x7fff71ef71d1 in ChFi3d_Builder::Compute() from /usr/lib/x86_64-linux-gnu/libTKFillet.so.7+0xe31
#7  0x7fff720ad7c3 in BRepFilletAPI_MakeChamfer::Build() from /usr/lib/x86_64-linux-gnu/libTKFillet.so.7+0x33
#8  0x7fff723be48e in PartDesign::Chamfer::execute() from /usr/lib/freecad-daily/lib/_PartDesign.so+0x60e
...

```

This output references functions from OCCT libraries. If this type of crash occurs, the problem may need to be reported and solved in OCCT rather than in FreeCAD.

See the forum threads for more information:

- Bug Chamfer bigger than 2mm crashes freecad
- Segfault when using part design fillet

### Topological naming

Edge numbers are not completely stable, therefore it is advisable that you finish the main design work of your solid body before applying features like fillets and chamfers, otherwise edges could change names and filleted edges would likely become invalid. When the Data**Use All Edges** property is `true` there is some protection from this. Because in such cases all the edges of the base object are used and there is no dependence on individual edge names.

Read more in topological naming problem.

Boolean Operation Chamfer PartDesign PartDesign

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
