# BIM Material
<!-- source: https://wiki.freecad.org/BIM_Material | version: 26.3 | category: User_Documentation -->

Layers Report BIM

| BIM Material |
| Menu location |
|---|
| Manage → Material |
| Workbenches |
|---|
| BIM |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

Shows the **BIM Material** dialog. The dialog allows to quickly and easily perform material-related operations, with extra focus on efficient working with many objects and many materials.

1. Create new material or multi-material.
2. Attribute an existing material or multi-material to selected object(s).

The BIM Material Manager

## Usage

1. Optionally select one or more BIM objects whose Data**Material** property you want to change. Objects without this property can also be selected, but will be ignored.
2. Press the Material button in the toolbar.
3. One of the following happens:

  - If there is no material in the active document:

    1. The Material Manager dialog is not displayed. Instead the Arch SetMaterial tool is started to create a material.
    2. If objects have been selected the created material is assigned to them if possible.

  - If there is at least one material or multi-material in the active document:

    1. The Material Manager dialog opens. See Material Manager tools.
    2. Optionally select a material or multi-material from the list.
    3. Press the OK button.
    4. If objects have been selected the selected material is assigned to them if possible.

## Material Manager tools

The materials Manager allows you to: The New Material task panel. The New Multi-material task panel.

- **Search materials by name**: Use the search box.
- **Assign a material to the selected objects**: Pressing OK with a material selected will assign it to the selected objects.
- **Create a material**: Press the New Material button.
- **Create a multi-material**: Press the New Multi-Material button.
- **Delete a material**: Right-click a material and choose "Delete".
- **Delete unused materials**: Press the Delete Unused button. All materials that are not used by any object will be removed.
- **Merge duplicate materials**: Press the Merge Duplicates button. Merges the materials with exact same names (ex. Concrete and Concrete) or exact same names with a numeric suffix (ex. Concrete and Concrete001) together.
- **Rename a material**: Right-click a material and choose "Rename".
- **Duplicate a material**: Right-click a material and choose "Duplicate". This will create an independent copy of the material.
- **Merge two materials together**: Right-click a material and choose "Merge To…", then select another material. The first one will be removed, and all objects that were using the first one will be assigned the second one.

### New material

TBD

#### Material properties

An Arch Material object will have the following properties

#### Data

Material

- Data**Description** (`String`): A description for this material.
- Data**Standard Code** (`String`): A standard code (MasterFormat, OmniClass, …).
- Data**Product URL** (`String`): A URL where to find information about this material.
- Data**Transparency** (`Percent`): The transparency value of this material.
- Data**Color** (`Color`): The color of this material.
- Data**Section Color** (`Color`): The color of this material when cut.

### New multi-material

TBD

## Relationship between BIM and Core material systems

Since version 1.0, FreeCAD contains two distinct and parallel systems for managing materials: a legacy, Python-based system primarily used by the BIM workbench, and a modern, C++ based system intended for global use in any workbench.

### Core material system

- **Architecture:** This system is designed around a centralized library model. The primary definition of a material is stored externally in files (e.g., .FCMat format) located in system-wide or user-specific directories. The Material Workbench documents this system in more detail.
- **Data Linking:** When a material is assigned to an object, the object does not store a full copy of the material's data. Instead, a hidden property named Data**Shape Material** is added to the object. This property holds a complete material object in memory, and upon saving the document, it serializes either a reference to an external library material using the material's object UUID property, or embeds a full copy of the material's data if it has no external source.
- **Workflow:** This approach ensures a single source of truth; updates to the central library file will propagate to all documents that link to it. However, it means document portability can be compromised if the corresponding material libraries are not present on another system. The materials themselves are not directly visible as objects within the document's Tree View.

### BIM material system

- **Architecture:** This system is designed around a document-centric model. A material is a standalone object within the document itself, an instance of `App::MaterialObjectPython`.
- **Data Storage:** The full definition of the material, including its properties like color and description, is stored directly within this object inside the .FCStd file. These material objects are visible in the Tree View, collected within a "Materials" group. When assigned, an object's Data**Material** property holds a direct link to this in-document material object.
- **Workflow:** This approach ensures document portability, as all material definitions are embedded. It also provides discoverability, as the materials used in a project are explicitly listed in the Tree View. However, it can result in data duplication and lacks a mechanism for centrally updating materials across multiple projects.

### Point of interaction: one-way import

The two systems do not have a deep or persistent integration. Their interaction is limited to a one-way data import initiated from the BIM system.

- **Mechanism:** The BIM/Arch material editor UI is capable of scanning the directories that contain the Core system's .FCMat library files. It presents these external materials to the user as available templates in the material task panel, when choosing a preset.
- **Process:** When a user selects an .FCMat material from this list, the BIM system performs the following actions:

1. It reads the data from the selected .FCMat file.
2. It uses this data to populate the fields for a new, native `App::MaterialObjectPython`.
3. This new object is then created within the active document.

Once this import process is complete, there is no further link between the newly created Arch/BIM material and the original .FCMat file. It is a one-time copy of the data at that specific moment. Subsequent changes to the source material in the Core library will have no effect on the Arch/BIM materials that were created from it.

### Physical vs. appearance properties

The FreeCAD material systems are designed with a distinction between a material's physical characteristics and its visual appearance. However, these properties differ significantly between the Core material system and the legacy BIM system.

#### Core material system

The Core, C++-based system provides an extensible framework for defining a wide range of material properties. It is organized into "Models," which are schemas that group related properties.

- **Physical Properties:** These define the engineering characteristics required for simulation and analysis. The system supports numerous models, including: Mechanical (e.g., `Density`, `YoungsModulus`, `PoissonRatio`), Thermal, Electromagnetic.
- **Appearance Properties:** These define the visual look for rendering. Multiple rendering models are supported, defining properties such as: `DiffuseColor`, `SpecularColor` `Shininess`, `Transparency`, Texture image paths and scaling.
- **Extensibility:** The model-based architecture is designed to be extensible. Add-on workbenches or future FreeCAD versions can introduce new models to support additional physical domains or render engines without altering the Core framework.

#### BIM material system

This legacy, Python-based system has a fixed and more limited set of properties, focusing primarily on visual representation and basic metadata for BIM workflows.

- **Physical Properties:** This system does not have a formal concept of physical properties for engineering analysis. It does not manage data like density or Young's Modulus.
- **Appearance Properties:** The properties are hard-coded and limited to a basic set necessary for architectural visualization and metadata, consisting of 6 properties: Data**Color**, Data**Section Color**, Data**Transparency** (appearance), Data**Description**, Data**Standard Code**, Data**Product URL** (metadata).
- **Extensibility:** The property set is fixed within the Python code and is not designed to be extended.

This distinction is critical: the Core system is necessary for any engineering analysis (like FEM), while the BIM system is tailored for architectural visualization and IFC compatibility.

### Coexistence and interoperability of material systems

While the long-term goal is full migration of the BIM workbench to the Core material system, a transition period requires understanding how they can coexist on a single object.

#### Can both systems be assigned to one object?

It is technically possible to assign a material from both systems to the same object (e.g., an Arch Wall). The two systems use different, non-conflicting properties to store their data:

- **Core System:** Uses the hidden Data**Shape Material** property.
- **BIM System:** Uses the visible Data**Material** property.

An object can have both of these properties simultaneously.

#### Dual-assignment workflow for maximum compatibility

For users who require both advanced engineering analysis and correct BIM data exchange (specifically IFC export), a "dual-assignment" workflow is currently the only viable approach.

**Why it is necessary:** The tools for different domains are coded to look for different properties.

- Workbenches like FEM read physical data exclusively from the Core material assigned to the Data**Shape Material** property.
- The IFC exporter is part of the BIM workbench and reads material information exclusively from the BIM material assigned to the Data**Material** property.

**Recommended Workflow:** Users who require physical and appearance material properties, and to ensure an object is fully functional across both domains, can perform the following two steps:

1. **Assign the Core Material:** Select the ** Material** option from the object's Tree View or 3D View context menu to assign the desired material. This makes the object's physical data available for analysis.
2. **Assign the BIM Material:** With the same object selected, use the BIM Material tool described on this page to assign a corresponding BIM material. This ensures the object will be exported to IFC with the correct material information.

**Caveats and Risks:** This workaround introduces a significant risk of **data desynchronization**. The two material assignments are completely independent. If you update the name or color of the BIM material, it will not affect the Core material, and vice-versa. Users must manually ensure that the two assigned materials are kept consistent to avoid conflicting information between their internal analyses and their external BIM deliverables. The BIM system's multi-material object, which has no equivalent in the Core system, must still be used and managed exclusively with BIM materials.

Layers Report BIM BIM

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
