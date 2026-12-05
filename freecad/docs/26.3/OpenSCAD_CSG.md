# OpenSCAD CSG
<!-- source: https://wiki.freecad.org/OpenSCAD_CSG | version: 26.3 | category: User_Documentation -->

## Import

### Supported Elements

- primitives: cube, sphere, cylinder, square, circle, polygon, polyhedron
- boolean: union, difference, intersection
- linearextrude, rotateextrude
- import (dxf, stl, off) (without scaling or transformation of origin)
- multmatrix
- color

### Unsupported Elements

- projection
- surface
- render (ignored)
- cgal operations: minkowski, glide, path, subdiv, hull

## Export

### Supported Elements

- primitives: Box, Cylinder, Cone, Torus
- boolean: Cut, Fuse, Common

### Fallback

Every object derived from Part::Feature which is not (yet) supported will get meshed and exported as a polyhedron element

## Related

- OpenSCAD Workbench
- Import Export
- FreeCAD Howto Import Export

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
OpenSCAD

- **Tools:** Replace Object, Remove Objects and Children, Refine Shape Feature, Mirror Mesh Feature, Scale Mesh Feature, Resize Mesh Feature, Increase Tolerance Feature, Convert Edges to Faces, Expand Placements, Explode Group, Add OpenSCAD Element, Mesh Boolean, Hull, Minkowski Sum

---

- **Additional:** Preferences, Import OpenSCAD code, CSG
