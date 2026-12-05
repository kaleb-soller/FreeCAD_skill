# Part Loft
<!-- source: https://wiki.freecad.org/Part_Loft | version: 26.3 | category: User_Documentation -->

RuledSurface Sweep Part

| Part Loft |
| Menu location |
|---|
| Part → Loft |
| Workbenches |
|---|
| Part |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.13 |
| See also |
|---|
| Part Sweep |
|  |

## Description

The **Part Loft** command creates a face, a shell, or a solid shape from two or more profiles (cross-sections).

Loft from three profiles which are two Part Circles and one Part Ellipse. Properties are Solid "True" and Ruled "True".

## Usage

1. There are several ways to invoke the command:

  - Press the Loft button.
  - Select the **Part →  Loft** option from the menu.

2. The **Loft** task panel opens.

  - In the *Available profiles* list on the left select the first profile and click on the right arrow to place it in the *Selected profiles* list on the right.
  - Repeat for the second profile and again if more than two profiles are desired.
  - Optionally use the up and down arrows to reorder the selected profiles.
  - Define options Create solid, Ruled surface, and Closed.

3. Press OK to close the task panel.
4. A **Loft** object will be created.

### Accepted geometry

- **Profiles:** can be a point (vertex), line (edge), wire or face. Edges and wires may be either open or closed. There are various Limitations, see below.

- App Link objects linked to the appropriate object types and App Part containers with the appropriate visible objects inside can also be used as profiles.

## Options

#### Create solid

If "Create solid" is set to "true", FreeCAD creates a solid, provided the profiles are closed; if set to "false", FreeCAD creates a face or a shell for either open or closed profiles.

#### Ruled surface

If "Ruled surface" is "true" FreeCAD creates a face, a shell or a solid from ruled surfaces.

#### Closed

If "Closed" is "true" FreeCAD attempts to loft the last profile to the first profile to create a closed loop.

For more information on how profiles are joined together see Part Loft Technical Details.

## Properties

See also: Property View.

A Part Loft object is derived from a Part Feature object and inherits all its properties. It also has the following additional properties:

### Data

Loft

- Data**Sections** (`LinkList`): Lists the sections used.
- Data**Solid** (`Bool`): False (default). True creates a solid.
- Data**Ruled** (`Bool`): False (default). True creates a ruled surface.
- Data**Closed** (`Bool`): False (default). True creates a closed loft by connecting last to first profile.
- Data**Max Degree** (`IntegerConstraint`): Maximum degree.

## Limitations

- A Part Loft has the same limitations as a Part Sweep.

- The results of a closed Loft may be unexpected, the Loft may develop twists or kinks. Lofting is very sensitive to the Placement of the profiles and the complexity of the curves required to connect the corresponding vertices in all the profiles.

RuledSurface Sweep Part Part

- **Primitives:** Cube, Cylinder, Sphere, Cone, Torus, Tube, Primitive, Shape Builder

---

- **Creation and modification:** New Sketch, Extrude, Revolve, Mirror, Scale, Fillet, Chamfer, Face From Wires, Ruled Surface, Loft, Sweep, Section, Cross-Sections, 3D Offset, 2D Offset, Thickness, Project on Surface, Appearance per Face

---

- **Boolean:** Compound, Explode Compound, Compound Filter, Linear Link Array, Polar Link Array, Circular Link Array, Path Link Array, Point Link Array, Boolean Operation, Cut, Union, Intersection, Connect Shapes, Embed Shapes, Cutout Shape, Boolean Fragments, Slice Apart, Slice to Compound, Boolean XOR, Check Geometry, Defeaturing

---

- **Other tools:** Box Selection, Shape From Mesh, Points From Shape, Convert to Solid, Reverse Shapes, Simple Copy, Transformed Copy, Shape Element Copy, Refine Shape, Set Tolerance, Persistent Section Cut, Attachment

---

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
