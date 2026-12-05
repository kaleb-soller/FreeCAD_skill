# Part CompoundFilter
<!-- source: https://wiki.freecad.org/Part_CompoundFilter | version: 26.3 | category: User_Documentation -->

ExplodeCompound LinkArrayLinear Part

| Part Compound‏‎Filter |
| Menu location |
|---|
| Part → Compound → Compound Filter |
| Workbenches |
|---|
| Part |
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

The **Part CompoundFilter** command can be used to extract the individual pieces of the result of e.g. a Part Slice operation, with which you have split an object.

It can extract children by their indexes, test children for collisions with stencil shape, and filter children based on their properties, such as length, area, volume.

If there is only one child in the result, the output is the child. If there is more than one child to output, the output is a new compound.

## Usage

1. Select the sliced object
2. There are several ways to invoke the command:

  - Press the Compound Filter button.
  - Select the **Part → Compound →  Compound Filter** option from the menu.

3. Select the CompoundFilter Object in the Tree View.
4. In the properties tab set "Filter Type" to "specific items".
5. Set items to the elements you want to extract:

  1. For a single piece this is a number starting with 0, i.e. if you want to extract the first element enter 0 in this field, 1 for the next element …
  2. If you want to extract more than one piece at a time separate the numbers with ";", e.g. a value of "0;2" will extract the first and the third element.
  3. The general case - which covers the possibilities mentioned above as well - is a list of index ranges, specified in Python notation, but without brackets. Ranges can be chained with semicolon. For example:

    - 7:10 take children of indexes 7, 8 and 9 (indexes are zero-based; range-to index is excluded).
    - 1;2  take children 1 and 2 (first range is child 1, second range is child 2, ranges joined by semicolon).
    - 0;-1 take first children (index 0) and last one (index -1 means last child, -2 - one but last, and so on).
    - 1:  take all but first child (missing index means "all the way to the end").
    - ::-1 take all children in reversed order.
    - ::2  take all odd-indexed children, i.e. indexes, 1,3,5,…, which are the elments 2,4,6, …
    - :;:  repeat the input compound twice.

6. If you want to extract another piece select the sliced object again. It is now placed under the CompoundFilter in the Tree View.
7. Repeat the selection procedure from above. The slice and its subelements will be displayed under both CompoundFilters; they are, of course not repeated in the model. A very fast way to extract another piece is to copy the CompoundFilter. But **watch out**: You are asked if you want to copy the elements under the CompoundFilter too, which you must answer with *no*, you don't want to copy them, you only reference them.

## Properties

- Data**Base**: Object to be filtered.
- Data**Filter Type** selectable options:

  - bypass: no filter. The original compound is output, unchanged.
  - specific items: extract the items listed in the "items" property
  - collision-pass: extract pieces that touch or intersect with 'Stencil' shape.
  - window-volume (default): extract all pieces which have a volume between "Window From" and "Window To" where 100% is the biggest piece - and not the unsliced object. The value of 100% is a reference value which can be overridden by "OverrideMaxVal".
  - window-area: the same as window-volume where the sliced area determines the selection instead of the volume.
  - window-length: the same as window-volume where the length of the edges determines the selection instead of the volume.
  - window-distance: extract children whose distance to 'Stencil' shape is within value window, defined by properties "Window From", "Window To", "Override Max Val".

- Data**Invert**: If set to true the list as described above is excluded instead of included.
- Data**Override Max Val**: Value window range is defined in percentages of maximum value. The maximum value is computed according to the following set of rules:

  - if 'OverrideMaxVal' is nonzero - use it.
  - otherwise, if 'Stencil' link is supplied - calculate the corresponding value of stencil shape (not applicable to window-distance 'FilterType')
  - otherwise, take maximum value from children in compound to be filtered.

- Data**Stencil**: Link to a stencil shape. For collision-pass and window-distance FilterType's, stencil is the object to test collision/distance against. For other "window-***" filter types, stencil is used to provide reference value for window percentages (maximum value override). In all other modes, 'Stencil' is ignored.
- Data**Window From**: Upper threshold percentage for selecting pieces, 100% is relative to the biggest piece.
- Data**Window To**: Lower threshold percentage for selecting pieces, 100% is relative to the biggest piece.
- Data**items**: List or range of elements to be selected if Filter Type is "specific items".

ExplodeCompound LinkArrayLinear Part Part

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
