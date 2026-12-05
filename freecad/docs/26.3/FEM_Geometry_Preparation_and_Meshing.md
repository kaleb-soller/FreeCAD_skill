# FEM Geometry Preparation and Meshing
<!-- source: https://wiki.freecad.org/FEM_Geometry_Preparation_and_Meshing | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Finite Element Analysis |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| N/A |
| Authors |
|---|
| NewJoker |
| FreeCAD version |
|---|
| 1.0 or above |
| Example files |
|---|
| *None* |
| See also |
|---|
| FEM Workbench |
|  |

## Background

Geometry preparation and meshing are crucial parts of preprocessing of simulations using Finite Element Method (FEM). While easily accessible simulation software connected with a CAD environment (such as the FEM Workbench in FreeCAD) makes it tempting to perform analyses on new designs right away, it is very important to remember that FEM is an advanced method and requires properly prepared geometry and mesh to provide reasonable, accurate results. The old *garbage in, garbage out* rule is particularly important here. There are also other crucial settings on which FEM accuracy highly depends (such as material properties and boundary conditions) but the first steps and some of the most common sources of issues are geometry preparation and meshing, discussed on this page.

## Types of geometry used for FEM in FreeCAD

- Lines (wires) - used for analyses with beam elements
- Surfaces - used for analyses with shell and 2D (plane stress/strain and axisymmetric) elements
- Solids - used for analyses with solid elements

## Choice of the type of geometry

While most designs consist of solids, it's often highly recommended to use wires or surfaces for FEM if the structure allows for that.

One should remember that beam, shell, plane stress/strain, and axisymmetric elements discussed below, if used in CalculiX, are not true elements of this kind (they don't use the classic element formulations known from literature and other software) - they are internally expanded to solids. Still, their use is recommended in the aforementioned cases, even in CalculiX.

### Beam models

If a part is slender (long and thin) and beam-like and has a regular cross-section of one of the currently supported beam section types (rectangular, box, elliptical, circular, or pipe), then it should be analyzed using beam elements (unless there are some specific forms of loading, response, or unavoidable geometry details that invalidate this assumption).

Basically, one should draw a centerline (some tips on how to extract it from existing solid geometry can be found in this forum thread - in short, use Draft Wire or Draft BSpline with proper snaps and lines as supports) and apply beam section with optional rotation.

There's no single rule dictating when beam elements can be used, but it's often advised that the cross-section dimensions should be < 1/10 of the part's length for the beam assumption to be valid.

introduced in 1.1: Very slender beams may have negligible bending stiffness and **truss** elements can be used to model them. These elements cannot sustain bending. They only transmit axial forces, not moments. To use them, enable the Data**Exclude Bending Stiffness** property of the CalculiX solver. Instead of a profile, the Data**Truss Area** property of the FEM ElementGeometry1D object is used to define their cross-section.

Slender part suitable for analysis with beam elements - centerline highlighted

### Shell models

If a part is thin-walled (such as sheet metal parts), then it should be analyzed using shell elements (unless accurate contact results are needed or some limitations of shell elements are encountered). This is very important and often overlooked. To obtain proper accuracy of results (especially when bending is involved), one needs a few elements (at least 3-5) in the thickness direction. In the case of thin-walled parts, this usually results in large meshes (especially when tetrahedrons are used since hexahedral elements can't be generated in FreeCAD) and high computational cost - high computer power requirements and long solving time.

To obtain the geometry suitable for analysis with shell elements, one should draw a midsurface of the part (some tips on how to extract it from existing solid geometry can be found in this forum thread, this one and this one - in short, apply PartDesign SubShapeBinder or Draft Facebinder, then Part Offset and finally use SubShapeBinder and Extrude to extend edges of the midsurfaces and thus close the gaps between them) and apply proper thickness. If offset is used, midsurface can be replaced with top or bottom surface. This may also help avoid material overlap.

Again, there's no single rule regarding the applicability of shell elements, but it's usually recommended that the thickness should be < 1/10 of a typical global dimension (length/width) for the shell assumption to be valid.

introduced in 1.1: Very thin shells may have negligible bending stiffness and **membrane** elements can be used to model them. These elements cannot sustain bending. To use them, enable the Data**Exclude Bending Stiffness** property of the CalculiX solver.

Thin-walled part suitable for analysis with shell elements - midsurface highlighted

### Planar models

In some cases, 2D analyses are also possible and can be enabled by setting the Data**Model Space** property of the CalculiX solver:

- **plane stress** - for thin parts that can be simplified to flat surfaces representing the profile for extrusion (thickness is defined in the same way as for shells), are loaded and deform only in-plane and have zero stress in the out-of-plane direction. Only two degrees of freedom are available - X and Y translation. Surfaces have to lie on the XY-plane in this case. This approach is quite common. For example, a thin plate subjected to tension can be analyzed this way.
- **plane strain** - for thick parts that can be simplified to flat surfaces representing the profile for extrusion (thickness is defined in the same way as for shells), are loaded and deform only in-plane and have zero strain in the out-of-plane directions. Only two degrees of freedom are available - X and Y translation. Surfaces have to lie on the XY-plane in this case. This approach is not so common. For example, a long dam, wall, or pipe subjected to uniform pressure at the whole length can be analyzed this way.
- **axisymmetric** - for parts that can be simplified to flat surfaces representing the profile of revolution (thickness is irrelevant here) and are loaded uniformly around the whole circumference. Only two degrees of freedom are available - radial and axial translation. Surfaces have to lie on the XY-plane, on the right of the Y-axis. This approach is very common. For example, some pressure vessels, rubber mounts, bushings, gaskets, flanges, and even bolted joints (treating the thread as axisymmetric) can be analyzed this way.

Parts suitable for 2D analyses and their highlighted profiles that will be used in such analyses. From the left - plane strain, plane stress and axisymmetric models. Revolution axis is also shown for the axisymmetric case. It must coincide with the global Y axis.

## Geometry validity

The geometry used for FEM has to be valid. Most importantly, there can't be any intersections. It's a common issue often occurring when assemblies are modeled without proper constraints between the parts. The Part SectionCut tool can help find such interferences between parts. Of course, Part Fuse may help resolve them if they are intentional. Other issues with the geometry (such as non-manifold geometries, redundant edges or faces and so on) also have to be fixed before proceeding to meshing. The Part CheckGeometry tool can be helpful but visual checks are also important. When preparing a simulation using solid elements and in doubt whether the part is really solid or just a closed shell, the aforementioned tools (Part SectionCut and *Shape Content* tab of the Part CheckGeometry tool output) may clarify this.

## Surface normals

In case of surface geometries used for analyses with shell and 2D elements, the normal directions of the surfaces might be important. They are used to distinguish the positive and negative side of a surface finite element mesh and affect analysis features such as pressure loads and contact. Moreover, 2D analyses (plane stress/strain and axisymmetric) with CalculiX require the normals to point in the positive Z direction. If they are inverted, negative jacobian errors will occur.

To check the normals, use one of the following approaches:

- enable Backlight in the Preferences and set the View**Lighting** property of the surface object to *One side* - the negative normal direction will appear darker,
- use the Normal Vector macro,
- mesh the surface shape in FEM - the mesh will be colored only on the positive normal side.

To invert the normals, use the Reverse shapes tool.

## Using surface meshes for FEM

Surface meshes, typically imported from STL, OBJ and similar files or created in the Mesh Workbench, can't be used directly for FEM. It is necessary to create a shape from mesh first. Then this shape can be meshed in the FEM workbench to create a surface (shell / 2D) finite element mesh. If a solid (3D) finite element mesh is needed, shape creation has to be followed by conversion to a solid.

The biggest issue with shapes created from surface meshes is that all their triangles become the faces of the generated shape. In FEM, this makes the assignment of analysis features (such as loads and boundary conditions) particularly problematic. In the case of planar surfaces, refinement after conversion to a solid may remove the redundant triangular faces. In practical scenarios, most will remain though and because of that, surface meshes are not recommended for use in FEM. CAD geometries (created in FreeCAD or imported from STEP/IGES files) should be used instead. Sometimes it may even make sense to recreate the geometry based on the surface mesh.

## Geometry simplification

### Defeaturing

Designs prepared in CAD software are typically too detailed to be suitable for FEM simulations. In many cases, it's necessary to simplify them first. This step is often overlooked but it's very important because it can be hard to obtain a good mesh when the part is too detailed and even if such a mesh is obtained eventually, it might be very dense, leading to unreasonable solving times. Thus, one should always look at the design and try to simplify it as much as possible, leaving only those geometric features that may have a significant impact on the results (strength/stiffness) and thus can't be ignored. The following features are typically omitted:

- small fillets and chamfers,
- small holes,
- other small details,
- welds,
- bolts, threads,
- decorative elements (logos, engravings).

The Part Defeaturing tool and add-on Defeaturing Workbench can be helpful when simplifying parts for simulations.

Original bracket geometry

Bracket geometry simplified using only the Part Defeaturing tool

### Replacing parts with boundary conditions

In the case of assemblies (more about them in one of the next sections), often some parts can be excluded from simulations and replaced with boundary conditions if they were attached to parts being analyzed. Such approach is valid if the excluded parts are significantly stiffer (in terms of structural stiffness so considering not only elasticity of the material but also geometry of the part) than the analyzed parts to which they were connected. That's because fixed boundary conditions introduce rigidity (as if the analyzed part was attached to an infinitely stiff component) and flexible supports like spring elements are not available in the FEM workbench of FreeCAD when using CalculiX (Elmer has FEM ConstraintSpring).

### Utilizing planar symmetry

Geometry simplification for FEM may also mean cutting it in one of the symmetry planes to make use of the planar symmetry assumption in the analysis. This assumption is valid only when all the following aspects of the model exhibit symmetry in a given plane:

- geometry,
- loads,
- boundary conditions,
- response (one has to be careful with frequency/buckling analyses utilizing symmetry - antisymmetric mode shapes won't be obtained).

The use of symmetry (1/2, 1/4 or 1/8 of the model) is recommended whenever possible since it can highly reduce the computational cost of the analysis. Another advantage is that it eliminates some rigid body motions, making it easier to constrain the part. A symmetry boundary condition should be applied to the faces belonging to the plane of the cut:

- translation in the direction normal to the symmetry plane should be blocked for solid parts,
- translation in the direction normal to the symmetry plane and rotations other than around the axis normal to the symmetry plane should be blocked for shell and beam parts.

Applied force should be properly reduced if the symmetry plane cuts the region to which the force is applied (irrelevant when pressure load is used).

Model of 1/8 of a cylindrical pressure vessel with symmetry boundary conditions and internal pressure load

### Utilizing cyclic symmetry

Another, less common type of symmetry available in FreeCAD FEM is cyclic symmetry. It can be defined using the tie constraint and makes it possible to analyze only a single representative sector of a structure consisting of such circular patterns around an axis. The assumption is that boundary conditions and loads also exhibit this form of symmetry. Tangential loads can be applied and thus torsion can be simulated this way. However, centrifugal load is commonly used with cyclic symmetry. This approach might be used e.g. for rotors, shafts, turbines, fans and flywheels.

## Geometry partitioning

### Partitioning basics

So-called partitioning is a division of the geometry into smaller segments. In other software, it's commonly used to allow hex meshing, but in FreeCAD it can be useful for other reasons too:

- creating subregions for analysis feature assignments,
- splitting parts into sections made of different materials,
- creating regions for mesh refinement,
- controlling the meshing algorithm by forcing it to follow additional edges (particularly useful to control Gmsh's mesh growth).

### Partitioning faces of solids with sketches

The main application of partitioning is when a load (or a boundary condition) has to be applied only to a selected region of the part's surface. The easiest way to achieve it for solid parts is to create a sketch with a proper contour on that face and use the Part Boolean Fragments tool to split the face with the sketch.

Part with a face partition for load or boundary condition application

### Partitioning volumes of solids with datum planes

Another reason for partitioning is when multiple materials have to be applied to a single part (without having to use multiple parts connected with each other). Then, partitioning can be done using a datum plane and Part Boolean Fragments tool with the *Compsolid* mode.

### Partitioning surface geometries with sketches

In the case of surface (shell) geometries, the easiest way to make a sketch-based partition could be to use the Boolean Fragments tool (like for the partitions on the faces of solids). However, as explained here, when mesh group creation is enabled in the FEM preferences, it may not work properly and the following approach should be used:

1. Create a face for one side using e.g. the Part MakeFace tool (e.g. a square plate with a circular hole).
2. Create a face for the other side in an equivalent way (e.g. a circular face filling the hole in the square plate).
3. Apply the Part Builder tool with the *Shell from faces* mode and disabled *Refine shape* checkbox to the previously created faces.

Square plate with a circular face partition

### Partitioning faces of solids with datum planes

Partitioning only the selected faces of a solid using datum planes instead of sketches without splitting the whole volume is also tricky. One possible approach is to:

1. Downgrade the body to faces.
2. Select that one face and datum plane and use the Slice apart tool.
3. Delete the Exploded Slice container without deleting its contents.
4. Select all faces and slices and Upgrade them to Shell.
5. Upgrade the Shell to Solid or use the Convert to solid tool.

Another way is to:

1. Create a subshapebinder of the face to be partitioned.
2. Split the subshapebinder with the datum plane using the Slice apart tool.
3. Create a new Body (to avoid cyclic dependency).
4. Create a new subshapebinder from the edges obtained from the intersection of the previous subshapebinder and datum plane.
5. Select the original Body and the new subshapebinder and use the Boolean fragments tool.

Other ideas can be found in this forum thread but they are more case-specific.

Cylindrical face of a hole partitioned with a plane to apply 180° load from a pin

## Assembly geometries

One of the current major limitations of the FEM workbench is that multiple meshes are not supported. In practice, this means that one cannot mesh each part of the assembly individually and then connect the parts with proper constraints for the analysis. Instead, it's necessary to create a single object containing all the parts of the assembly and mesh it. There are several different options here, all relying on Part boolean tools. The choice depends on the desired effect - whether the individual parts/volumes and their boundaries should be selectable (e.g. for material assignments or definitions of boundary conditions acting on internal faces) or not:

- Part Fuse - merges the parts, making it impossible to select them individually e.g. for material definitions,
- Part Compound - creates a compound object, making it possible to select individual parts,
- Part JoinConnect - works like Part Fuse, merges the parts, making it impossible to select them individually,
- Part BooleanFragments - works like Part Compound, making it possible to select individual parts.

It's important to mention that if the parts are exactly touching, a continuous mesh will be created on the boolean object and no constraints will be needed for the simulation (unless Part Compound is used and nodes aren't coincident or Gmsh's *Coherence Mesh* property / Netgen's *Glue* property is set to `false`). If there's even a small gap (or an intersection within a Part Compound) between the parts, the mesh won't be continuous and constraints like tie or contact will be needed. Running a frequency analysis is a good way to reveal if the mesh is continuous or not - if the parts are not connected, the first mode shapes with deformation visualized using Warp filter will show separation - the parts will "fly away".

The first mode shape of a frequency analysis visualized with the Warp filter - two cubes with a small initial gap were analyzed

It is often advised to use Boolean fragments with Compsolid mode and then apply a Compound filter to it, particularly when analyzing multi-material assemblies and solids embedded in other solids without cutouts (like in the FEM Shear of a Composite Block tutorial). As can be seen in the *Shape Content* tab of the Check geometry tool (it is important to use this tool when in doubt in such cases), the Compound filter removes the Compound and leaves only the Compsolid consisting of multiple solids connected by their faces. This approach is recommended because a compound is just a container with topologically unconnected shapes and may include all kinds of shapes, so the mesher may not be able to use it properly (mesh just the solids as the user wishes). Operations such as Boolean fragments always create Compounds, and the Compound filter is used to extract the relevant shape out of the Compound. When using this approach, even tiny gaps/misalignments should still be avoided. Otherwise, it might be necessary to use non-default Compound filter settings as shown in this forum thread.

When working with 2D (surface/shell) geometries having multiple connected/embedded regions (such as 2D electromagnetic models with air domain), using Boolean fragments may cause a similar issue to the one when Compound filter is not applied in the case of 3D (solid) geometries. Boolean fragments results not in a shell, but rather in a Compound (without shells). When working with a Compound itself, the meshers renumber the elements and there is no guarantee that the references in analysis feature definitions will be correct (usually, there is some change in the edge numbering). Since Boolean fragments tool doesn't have a Shell mode (and CompSolid works only on solids), it might be best to prepare the multi-material 2D geometries using techniques such as the one described in the section about partitioning surface geometries with sketches. The general idea is to build such a geometry from segments instead of splitting it later on.

Workarounds for errors such as:

```
ERROR: femelement_table != count_femelements
Error in get_femelement_sets -- > femelements_count_ok() failed!

```

and:

```
*ERROR in calinput: no material was assigned
to element …

```

include:

- leaving the last material without any solid assigned (it will be automatically assigned to all solids that aren't referenced in other material definitions),
- using Netgen instead of Gmsh to create the mesh,
- separating the parts a bit and applying tie constraints to connect them in the simulation.

Such errors are caused by missing or overlapping material definitions in some elements. This forum post lists references that show it in a clear way and the whole thread can be helpful in the case of similar issues as well.

### Selection of interior entities

Selection of internal regions (e.g. faces/volumes) can be tricky. It might be needed for the application of different materials, body loads or boundary conditions (especially in thermal and electromagnetic analyses with cores/inclusions or external fluid domains). Several ways are possible:

- introduced in 1.1: using the Clarify Selection tool - currently the easiest method,
- enabling clipping plane for the time of selection and picking internal faces,
- enabling transparency and using the Selection View with the *Picked object list* option checked as described here,
- selecting another, external object and editing the *References* property on the *Data* tab of a given analysis feature (requires manual specification of the geometric object's name and number - make sure the line corresponding to this object is still highlighted and no other unwanted objects are highlighted after entering the name with the number and click on it if it's not highlighted before confirming with OK).

Manually editing the *References* property

introduced in 1.1: If the selected face of CompSolid (Boolean fragments with CompSolid mode + Compound filter standard workflow described in the Assembly geometries section) belongs to two solids, a pop-up menu appears, allowing the selection of the proper solid.

When selecting geometrical entities for analysis features, make sure that you select the entities belonging to the meshed object. For example, it's a common mistake to hide the boolean object (e.g., Compound filter) and select its base objects instead. Such mistakes are particularly common for interior entities (since it's easier to hide the boolean and select the base objects), but may also happen in other cases. Always verify that the selected objects are named, e.g., *CompoundFilter.Solid1* instead of, e.g., *Box1.Solid1*.

## Meshing basics

### Choosing element size

Too coarse mesh is one of the most common sources of inaccuracies and other issues in FEM. It's often a partial fault of automatic mesher settings - they typically generate very coarse, unsuitable meshes when the element size is not manually specified but left with a default value. One should always know the approximate dimensions of the part, especially the size of the smallest relevant feature (Std Measure tool can be used to find it) and specify the proper maximum element size based on that. There is also a minimum element size setting that can prevent the creation of too tiny elements around small geometric features which may lead to unnecessarily dense meshes (and sometimes even FreeCAD crashing or freezing when trying to generate such meshes). Generally speaking, it's better to start with a coarser mesh (taking less time to generate), see what it looks like (some experience is necessary) and refine it if necessary. It often makes sense to use dense mesh only around the areas of interest (locations with large stress gradients/concentrations - notches) and relatively coarse mesh away from them. This way, the number of elements can be significantly reduced, leading to shorter solving times. Local mesh refinement is defined using FEM MeshRegion.

Default, too coarse mesh

Globally refined mesh

Locally refined mesh

### Choosing element type

The choice of element type is not easy and depends on many factors but the general rule is that hexahedral and quadrilateral elements are preferable over tetrahedral and triangular ones. However, complex geometries can't be meshed with hexahedral elements and FreeCAD has very limited capabilities of their generation (see the Hex meshes section below). However, meshes with hexahedral elements can be imported from external meshers such as Gmsh and used in the FEM workbench as shown in this video.

### Choosing element order

The choice of element order (first or second) depends on the analysis conditions but in most cases, second-order elements are preferred. This is particularly the case with triangular and tetrahedral elements - their first-order (linear) versions are normally not recommended for regular usage and they should be used only as filler elements in regions of low importance. However, since FreeCAD can't properly generate hexahedral elements, linear tetrahedrons can be used in some cases, if the meshes are dense enough. Especially when performing analyses with contact.

## Quad and hex meshes

### Quad meshes

Quadrilateral elements can be generated on surface geometries using both meshers:

- Gmsh - set the Data**Algorithm 2D** property to *Quasi-structured Quad* (currently, it doesn't work for 2nd order elements) or enable the Data**Recombine All** property and select the Data**Recombination Algorithm**,
- Netgen - enable the Data**Quad Dominated** property.

Quad-dominated mesh generated with Netgen

### Hex meshes

Hexahedral meshes can be generated on volume geometries using both meshers with some significant limitations:

- Gmsh - set the Data**Subdivision Algorithm** to *All Hexahedra* - however, the resulting elements are not shaped as expected from hexahedral meshes used in practice,
- Netgen - introduced in 1.1: for simple extruded shapes, hex or hex-dominated meshes can be created by extrusion if the Data**Quad Dominated** property is enabled and the Data**ZRefine** property is set to *Regular* (*Custom* requires specifying the height of each element in the extrusion direction). The extrusion direction can be changed from the default Z using the Data**ZRefine Direction** property. Element height can be specified as a fraction of the total height using the Data**ZRefine Size** property. This approach works only for first-order meshes (unless the generated elements are all hexahedrons).

Hex-dominated mesh generated with Netgen's ZRefine algorithm

## Negative Jacobians

If the above rules are followed (especially regarding geometry validity, defeaturing and element size selection), the mesh should be generated correctly. However, in some cases, the geometry can't be simplified too much, or the modeling procedure is appropriate but leads to small edges and faces anyway. Then meshing with second-order elements may fail due to negative Jacobians. The reason is that meshers have to follow the CAD model and put the mid-side nodes of second-order elements on the geometry. With more complex shapes, it may lead to elements being stretched so much that they become inverted. Jacobian is one of the most common mesh quality measures. It represents the element's deviation from the ideal shape. It becomes negative when the element turns inside out (becomes inverted) either due to large deformation during the analysis (not considered here) or because of the aforementioned meshing issues. Negative Jacobians in FreeCAD FEM might be reported by Gmsh or by CalculiX. Their locations in the mesh are highlighted when CalculiX analyses are submitted using the Run solver calculations button. The following tips can help eliminate them:

- set the *Second Order Linear* property of the FEMMeshGmsh or FEMMeshNetgen object to *true* - this results in the mid-side nodes of second-order elements being just added in the middle of straight (initially) first-order element edges, without snapping them to the geometry and resolves the issue in most cases,
- use Netgen instead of Gmsh - Netgen is known to be less prone to negative Jacobian issues but also doesn't report them so the user may find out only when submitting the analysis,
- further reduce the element size,
- export the geometry, try meshing it in Gmsh or Netgen (NGSolve) GUI or other standalone mesher (like Salome_Meca) - those tools have additional features that can help get rid of negative Jacobians (for example, Gmsh has so-called "High-order tools"),
- use first-order elements - should be done only as a last resort since first-order tetrahedrons are known for their inaccuracy.

Regardless of those tips, it's important to emphasize once again that negative Jacobians are usually the fault of messy modeling approaches and lack of geometry preparation for analysis (especially common with STEP models downloaded from various websites). Even if the mesh is eventually generated in such cases, the results are likely to be of poor quality (recall the GIGO rule mentioned in the first paragraph). Thus, geometry clean-up and preparation for FEM should always be the priority.

## Mesh convergence studies

Mesh convergence studies are recommended in all serious projects requiring accurate results. The reason is that the results can change a lot, approaching correct values when the mesh is refined. The following approach should be used:

1. After obtaining the first results and noting them (usually maximum von Mises stress, von Mises stress at a given location and maximum displacement), refine the mesh (globally or better locally - with FEM MeshRegion) and rerun the simulation.
2. Check the results and note their new values. If they differ significantly from the initial results, refine the mesh further and rerun the analysis.
3. Repeat the process if the results still change (usually grow) significantly with mesh refinement.

It usually helps to create a plot with a given result vs mesh density. This way it's easier to notice when the results start to converge. The acceptable difference in results between two runs is usually around a few percent (e.g. below 5%).

In some cases, it may happen that the maximum stress will be growing indefinitely regardless of how dense the mesh will be. Such a non-physical effect is known as a stress singularity. It may occur due to the following reasons:

- concentrated forces applied to solid and shell models,
- boundary conditions applied to points (individual nodes),
- sharp corners,
- contact occurring at a corner.

Typical ways of dealing with stress singularities are:

- applying loads and boundary conditions to small areas instead of points - see the section about partitioning above,
- adding small fillets to sharp corners (an exception to the rule of omitting small fillets when simplifying the geometry for FEM),
- including plasticity in material behavior to enable stress redistribution and limit the stresses to values allowed by the plasticity definition while observing the proper level of yielding (plastic strain),
- ignoring singularities and reading stresses away from them if possible (based on St. Venant’s Principle).

Typical mesh convergence plots:
 - displacement (**green curve**) converges quickly,
 - maximum stress at a notch like a hole (**blue curve**) needs more iterations of mesh refinement to converge,
 - maximum stress at a sharp corner with a fixed boundary condition (**red curve**) doesn't converge at all. Stress singularity occurs and a small fillet would have to be added and the connection would have to be modeled in more realistic, flexible way to avoid this behavior.

FEM

- New Analysis

- **Materials:** Solid Material, Fluid Material, Non-Linear Mechanical Material, Reinforced Material (Concrete); Material Editor

- **Element Geometry:** Beam Cross Section, Beam Rotation, Shell Plate Thickness, Fluid Section for 1D Flow

---

- **Electromagnetic Boundary Conditions:** Electromagnetic Boundary Condition, Current Density Boundary Condition, Magnetization Boundary Condition, Electric Charge Density

- **Fluid Boundary Conditions:** Initial Flow Velocity Condition, Initial Pressure Condition, Flow Velocity Boundary Condition

- **Geometrical Analysis Features:** Plane Multi-Point Constraint, Section Print Feature, Local Coordinate System

- **Mechanical Boundary Conditions and Loads:** Fixed Boundary Condition, Rigid Body Constraint, Displacement Boundary Condition, Contact Constraint, Tie Constraint, Spring Boundary Condition, Force Load, Pressure Load, Centrifugal Load, Gravity Load

- **Thermal Boundary Conditions and Loads:** Initial Temperature, Heat Flux Load, Temperature Boundary Condition, Body Heat Source

- **Overwrite Constants:** Constant Vacuum Permittivity

---

- **Mesh:** Mesh From Shape by Netgen, Mesh From Shape by Gmsh, Mesh Refinement, Mesh Group, Erase Elements, FEM Mesh to Mesh; **GMSH Refinements:** Distance-Based Refinement, 2D Boundary Layer, Shape-Based Refinement, Manipulate Refinement, Advanced Refinement Types, Structured Transfinite Curve, Structured Transfinite Surface, Structured Transfinite Volume

- **Solve:** Solver CalculiX, Solver Elmer, Solver Mystran, Solver Z88; **Mechanical Equations:** Elasticity Equation, Deformation Equation; **Electromagnetic Equations:** Electrostatic Equation, Electricforce Equation, Magnetodynamic Equation, Magnetodynamic 2D Equation, Static Current Equation; Flow Equation, Flux Equation, Heat Equation, Solver Job Control, Run Solver

- **Results:** Purge Results, Show Result, Apply Changes to Pipeline, Post Pipeline From Result, Pipeline Branch, Warp Filter, Scalar Clip Filter, Function Cut Filter, Region Clip Filter, Contours Filter, Glyph Filter, Line Clip Filter, Stress Linearization Plot, Data at Point Clip Filter, Calculator Filter; **Filter Functions:** Plane, Sphere, Cylinder, Box; **Data Visualizations:** Create Lineplot, Create Histogram, Create Table

- **Utilities:** Clipping Plane on Face, Remove All Clipping Planes, FEM Examples

---

- **Context Menu:** Clear FEM Mesh, Clear Mesh Groups, Display Mesh Info

- **Additional:** Preferences; FEM Install, FEM Mesh, FEM Solver, FEM CalculiX, FEM Concrete; FEM Element Types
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
