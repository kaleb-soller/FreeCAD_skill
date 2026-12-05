# App DocumentObject
<!-- source: https://wiki.freecad.org/App_DocumentObject | version: 26.3 | category: User_Documentation -->

## Introduction

An App DocumentObject object, or formally an `App::DocumentObject`, is the base class of all object classes handled in the document.

In general terms, a "DocumentObject" is any "thing" that can appear in the Tree View, and which is saved and restored when opening a document.

Tree View showing different objects in the document. Each of them is a "document object", ultimately derived from the base `App::DocumentObject` class.

Simplified diagram of the relationships between the core objects in FreeCAD

## Usage

The App DocumentObject is an internal class, so it cannot be created from the graphical interface, nor is it meant to be used by itself. It just defines the basic behavior and properties of objects in the program.

Some of the most important DocumentObjects are the following:

- The App FeaturePython class, an empty object that can be used for different purposes, depending on the added properties.
- The App GeoFeature class, the base object of all geometrical objects, that is, of objects that have a Placement property that defines their position in the 3D View.
- The Part Feature class, derived from App GeoFeature, and the parent class of objects with 2D and 3D topological shapes.
- The Mesh Feature class, derived from App GeoFeature, and the parent class of objects with 2D and 3D meshes.

## Properties

See Property for all property types that scripted objects can have.

See Part Feature for an explanation of the properties listed below.

### Data

Base

- Data**Label** (`String`)
- Data (Hidden)**Label2** (`String`)
- Data (Hidden)**Expression Engine** (`ExpressionEngine`)
- Data (Hidden)**Visibility** (`Bool`)

## Scripting

See also: FreeCAD Scripting Basics and scripted objects.

See Part Feature for the general information on adding objects to the document.

A DocumentObject is created with the `addObject()` method of the document. However, in general, there is no need to create this object manually. It is usually better to subclass one of the more complex classes, for example, App FeaturePython, App GeoFeature, Part Feature, Part Part2DObject, etc.

```
import FreeCAD as App

doc = App.newDocument()
obj = App.ActiveDocument.addObject("App::DocumentObject", "Name")
obj.Label = "Custom label"

```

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
