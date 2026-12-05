# Feature
<!-- source: https://wiki.freecad.org/Feature | version: 26.3 | category: User_Documentation -->

## Introduction

In FreeCAD the word "Feature" is normally used to refer to a PartDesign Feature object (`PartDesign::Feature` class) that is defined by the PartDesign Workbench. This is an operation or modelling step performed to create or modify a solid Shape following the feature editing paradigm.

See PartDesign Feature for more information about this type of object.

## Usage

1. Switch to the PartDesign Workbench.
2. Press PartDesign Body.
3. Press PartDesign NewSketch to create a new Sketch.
4. Create a closed wire, and then use PartDesign Pad to extrude the sketch, and create an initial solid. This initial solid is the initial Feature.
5. Add more sketches and pads, and use other tools of the PartDesign Workbench to modify and transform the initial solid. Each of these steps correspond to Features of the Body.
6. Alternatively, add primitive objects, like PartDesign AdditiveBox and PartDesign SubtractiveCylinder. Any number of additive and subtractive steps are Features that are used to create a final volume.

## Notes

In the general sense, a "Feature" can be any modelling step used to create a final Shape, with any tool of any workbench.

- For example, in the Part Workbench, in the constructive solid geometry workflow, a "Feature" could be any boolean operation, like Part Fuse, Part Cut, or Part Common.

In a more specific sense, a "Feature" is a modelling step used inside a PartDesign Body.

- For example, PartDesign AdditiveCylinder, PartDesign AdditiveLoft, PartDesign Pocket, PartDesign SubtractiveCone, etc., are all "Features".

PartDesign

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
Part

- **Primitives:** Cube, Cylinder, Sphere, Cone, Torus, Tube, Primitive, Shape Builder

---

- **Creation and modification:** New Sketch, Extrude, Revolve, Mirror, Scale, Fillet, Chamfer, Face From Wires, Ruled Surface, Loft, Sweep, Section, Cross-Sections, 3D Offset, 2D Offset, Thickness, Project on Surface, Appearance per Face

---

- **Boolean:** Compound, Explode Compound, Compound Filter, Linear Link Array, Polar Link Array, Circular Link Array, Path Link Array, Point Link Array, Boolean Operation, Cut, Union, Intersection, Connect Shapes, Embed Shapes, Cutout Shape, Boolean Fragments, Slice Apart, Slice to Compound, Boolean XOR, Check Geometry, Defeaturing

---

- **Other tools:** Box Selection, Shape From Mesh, Points From Shape, Convert to Solid, Reverse Shapes, Simple Copy, Transformed Copy, Shape Element Copy, Refine Shape, Set Tolerance, Persistent Section Cut, Attachment

---

- **Preferences:** Preferences, Fine tuning
Document objects

- **Core:** App DocumentObject
- **Basic:** App FeaturePython, App GeoFeature, Part Feature, Mesh Feature, Fem FemMeshObject
- **Internal shapes:** Part TopoShape, Mesh MeshObject, Fem FemMesh

---

- **Structure:** App DocumentObjectGroup (Std Group), App Part (Std Part), App Link (Std LinkMake)
- **Derived:** Part Part2DObject, Sketcher SketchObject, PartDesign Body, PartDesign Feature

---

- **Explanation:** Model, Shape, Body, Feature, Part, Assembly, Mesh, Sketch, Drawing, Datum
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
