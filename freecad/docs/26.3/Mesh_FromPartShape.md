# Mesh FromPartShape
<!-- source: https://wiki.freecad.org/Mesh_FromPartShape | version: 26.3 | category: User_Documentation -->

Export RemeshGmsh Mesh

| Mesh FromPartShape |
| Menu location |
|---|
| Meshes → Mesh From Shape |
| Workbenches |
|---|
| Mesh |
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

The **Mesh_FromPartShape** command creates non-parametric mesh objects (Mesh Features) from shape objects (Part Features).

This command is the counterpart of the Part ShapeFromMesh command.

## Usage

1. Optionally select one or more objects.
2. There are several ways to invoke the command:

  - Press the Mesh From Shape button.
  - Select the **Meshes →  Mesh From Shape** option from the menu.

3. The **Tessellation** task panel opens.
4. While the task panel is open you can create a new selection or change an existing selection.
5. Select the tab for the mesher you wish to use.
6. Specify the required settings. See Meshers.
7. Press the OK button to close the task panel and finish the command.

## Meshers

These are the available meshers and their settings:

### Standard mesher

- **Surface deviation**: the maximum linear deviation of a mesh section from the surface of the object.
- **Angular deviation**: the maximum angular deviation from one mesh section to the next. This setting is used when meshing curved surfaces.
- **Relative surface deviation**: if checked, the maximum linear deviation of a mesh segment will be the specified **Surface deviation** multiplied by the length of the current mesh segment (edge).
- **Apply face colors to mesh**: if checked, the mesh will get the face colors of the object.
- **Define segments by face colors**: if checked, mesh segments will be grouped according to the colors of the object's faces. These groups will be exported for mesh output formats supporting this feature (the OBJ format for example).

### Mefisto mesher

- **Maximum edge length**: the maximum edge length of the mesh. A smaller value results in a finer mesh. Specifying `0`, or unchecking the checkbox, results in a very coarse mesh.

  - If you press the Estimate button the mesher will enter an estimated value for the **Maximum edge length**. This value is not very reliable if multiple objects have been selected.

### Netgen mesher

- **Fineness**: select an options for the finesse of the mesh:

  - **Very coarse**
  - **Coarse**
  - **Moderate**
  - **Fine**
  - **Very fine**
  - **User defined**: for this option the following settings can be specified:

    - **Mesh size grading**: a smaller value results in a finer mesh. The value must be in the `0.1` - `1.0` range.
    - **Element per edge**: a larger value results in a finer mesh. The value must be in the `0.2` - `10.0` range.
    - **Element per curvature radius**: a larger value results in a finer mesh. The value must be in the `0.2` - `10` range.

- **Optimize surface**: if checked, the surface shape will be optimized.
- **Second order elements**: if checked, second order elements will be generated resulting in a finer mesh.
- **Quad dominated**: if checked, the mesh will preferably use quadrilateral faces.

### Gmsh mesher

For Linux users: the external Gmsh module is required.

- **Meshing**: select a meshing option:

  - **Automatic**
  - **Adaptive**
  - **Delaunay**
  - **Frontal**
  - **BAMG**
  - **Frontal quad**
  - **Parallelograms**
  - **Quasi-structured quad**

- **Max. element size**: a smaller value results in a finer mesh. Specify `0` to have this size automatically determined.
- **Min. element size**: a smaller value results in a finer mesh. The value should be smaller than the **Max. element size**. Specify `0` to have this size automatically determined.
- **Angle**: seems to be unsupported at this time.
- **Path**: press the … button and browse to the gmsh.exe path.
- If the meshing process takes too long you can press the Kill button to abort it.
- Press the Clear button to remove the information in the text area.

## Notes

- This command is not restricted to objects created with the Part workbench. It can create a mesh from any object that has a shape including objects created with the PartDesign workbench.
- The Std Export command can export shape objects directly to a mesh format.
- See also: Export to STL or OBJ tutorial.

## Properties

See: Mesh Feature.

## Scripting

See also: FreeCAD Scripting Basics.

To create a mesh object from a shape object use the `meshFromShape` method of the MeshPart module. This method has several signatures. The signature determines the mesher that will be used. The example below uses the Mefisto mesher signature.

```
import FreeCAD, Part, Mesh, MeshPart

cyl = FreeCAD.ActiveDocument.addObject("Part::Cylinder", "Cylinder")
FreeCAD.ActiveDocument.recompute()

msh = FreeCAD.ActiveDocument.addObject("Mesh::Feature", "Mesh")
msh.Mesh = MeshPart.meshFromShape(Shape=cyl.Shape, MaxLength=1)
msh.ViewObject.DisplayMode = "Flat Lines"

```

Export RemeshGmsh Mesh Mesh

- **Miscellaneous:** Import Mesh, Export Mesh, Mesh From Shape, Regular solid, Unwrap Mesh, Unwrap Face
- **Modifying:** Harmonize Normals, Flip Normals, Fill Holes, Close Holes, Add Triangle, Remove Components, Remove Components Manually, Smooth, Refinement, Decimate, Scale

---

- **Boolean:** Union, Intersection, Difference
- **Cutting:** Cut, Trim, Trim With Plane, Section From Plane, Cross-Sections
- **Components and segmentation:** Merge, Split by Components, Segmentation, Segmentation From Best-Fit Surfaces

---

- **Analyze:** Evaluate and Repair, Face Info, Curvature Plot, Curvature Info, Evaluate Solid, Bounding Box Info
- **Additional:** Import Export Preferences, OpenSCAD Workbench, Mesh Scripting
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
