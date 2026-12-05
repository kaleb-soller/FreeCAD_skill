# Import Export Preferences
<!-- source: https://wiki.freecad.org/Import_Export_Preferences | version: 26.3 | category: User_Documentation -->

Preferences Editor Start up and Configuration Index

## Introduction

FreeCAD can import and export many file formats. For some formats dedicated preferences exist. These can be found in the Preferences editor. In the menu select **Edit → Preferences** and then **Import-Export**.

Not all import and export preferences pages are available by default. For some a workbench has to be loaded first.

## Notes

### TechDraw pages

The SVG preferences listed here are not used by the TechDraw Workbench. And for DXF export TechDraw always uses the new C++ exporter. The related commands are: Export Page as SVG and Export Page as DXF, and the TechDraw export option: **File →  Export → Technical Drawing (*.svg *.dxf *.pdf)**.

### IFC files

Some NativeIFC specific IFC import and export preferences can be found under the BIM Preferences.

### OpenSCAD files

The import and export preferences for OpenSCAD files can be found under the OpenSCAD Preferences.

## Related

See the following pages for additional information:

- Import Export: A table listing all supported file formats.
- FreeCAD Howto Import Export: A list of tutorials that can help users convert data from one format to another.

## Available preferences

### DAE

The Collada DAE (Digital Asset Exchange) format is a standard file format for exchange of Mesh data. FreeCAD can import meshes from .dae files, and export Shape-based objects to the .dae format.

Note for Linux users: To handle this file format FreeCAD requires the pyCollada module.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Scaling factor** | All dimensions in the file will be scaled with the specified factor. |
| **Mesher** | Sets the meshing program that should be used. If using *Netgen*, make sure that it is available. This can be checked by using the Mesh Workbench and creating a mesh using Netgen. If it is not available another version of FreeCAD, compiled with Netgen, must be installed. |
| **Tessellation** | The tessellation value to use with the *Builtin* and the *Mefisto* meshing program. |
| **Grading** | The grading value to use for meshing using *Netgen*. This value describes how fast the mesh size decreases. The gradient of the local mesh size `h(x)` is bound by `abs(Δh(x)) ≤ 1/value`. |
| **Segments per edge** | The maximum number of segments per edge. |
| **Segments per radius** | The number of segments per radius. |
| **Second order** | Allow a second order mesh. |
| **Optimize** | Allow optimization. |
| **Allow quads** | Allow quadrilateral faces. |

### DWG

DWG (from drawing) is a proprietary, closed source, binary file format for storing 2D and 3D design data and metadata. FreeCAD requires external converters to process DWG files.

**Note:** All settings for the DXF file format also apply to DWG.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Conversion method** | Select the DWG converter to use: - **Automatic**: FreeCAD will try to find a converter automatically following the order of the rest of this list. For LibreDWG the OS search path is searched (`os.getenv("PATH")`), for the other converters default installation paths are assumed. - **LibreDWG**: LibreDWG is an open-source DWG reading and writing library. It lacks support for several DWG entities, and may not always give faithful results. - **ODA Converter**: The ODA File Converter is a free utility provided by the Open Design Alliance. It gives very good and reliable results. - **QCAD pro**: QCAD pro is the paid version of the open-source QCAD DXF-based 2D CAD platform. Its DWG converter uses the Teigha libraries from the OpenDesign Alliance and therefore gives the same good results as the ODA File Converter. |
| **Path to file converter** | If FreeCAD is unable to find a converter you need to specify a path here: - LibreDWG: dwg2dxf or dxf2dwg on Linux and macOS, dwg2dxf.exe or dxf2dwg.exe on Windows. Either filename can be specified for both the conversion from DWG and to DWG. - ODA Converter: ODAFileConverter on Linux and macOS, ODAFileConverter.exe on Windows. - QCAD pro: dwg2dwg (a bash script) on Linux and macOS, dwg2dwg.bat on Windows. The path must contain the correct filename. |

### DXF

AutoCAD DXF (Drawing eXchange Format) is a proprietary format to exchange CAD data between AutoCAD and other programs.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Show the importer dialog when importing a file** | If checked, this preferences dialog will be shown when importing or exporting DXF files. |
| **Use legacy importer** | If checked, use the legacy Python importer. This importer is more feature-complete but slower and requires an external library. The legacy importer uses the **Edit → Preferences → Draft → General settings → Internal precision level** preference. For an accurate import result set this value to 8 or higher. |
| **Use legacy exporter** | If checked, use the legacy Python exporter. This exporter is more feature-complete but slower and requires an external library. |
| **Allow FreeCAD to automatically download and update the DXF libraries** | By checking this, you will allow FreeCAD to download the Python converter for DXF import and export. This converter cannot be bundled with FreeCAD because it has a different software license. |
| **Editable Draft objects (highest fidelity, slowest)** | If checked, creates fully parametric Draft objects. Block definitions are imported as reusable objects (Part Compounds) and instances become 'App::Link' objects, maintaining the block structure. Best for full integration with the Draft workbench. |
| **Editable Part primitives (high fidelity, slower)** | If checked, creates parametric Part objects (e.g., Part::Line, Part::Circle). Block definitions are imported as reusable objects (Part Compounds) and instances become 'App::Link' objects, maintaining the block structure. Best for script-based post-processing and Part workbench integration. |
| **Individual Part shapes (balanced, recommended)** | If checked, creates a non-parametric shape for each DXF entity. Block definitions are imported as reusable objects (Part Compounds) and instances become 'App::Link' objects, maintaining the block structure. Good for referencing and measuring. |
| **Fused Part shapes (lowest fidelity, fastest)** | If checked, merges all geometry per layer into a single, non-editable shape. Block structures are not preserved; their geometry becomes part of the layer's shape. Best for importing and viewing very large files with maximum performance. |
| **Global scaling factor** | Scale factor to apply to DXF files on import. The factor is the conversion between the units of your DXF file and millimeters. Example: for files in millimeters: 1, in centimeters: 10, in meters: 1000, in inches: 25.4, in feet: 304.8. |
| **Import** | Select what will be imported. If **Texts and dimensions** is checked, text, mtext, and dimension entities will be imported as Draft objects. If **Points** is checked, point entities will be imported. If **Paper space objects** is checked, entities from the paper space will also be imported. By default, only model space is imported. If **Anonymous blocks (*-blocks)** is checked, anonymous blocks (which have names beginning with a *) will be imported too. If **Hatch boundaries** is checked, the boundaries of hatch objects will be imported as closed wires. (Legacy importer only) |
| **Use colors from the DXF file** | If checked, colors will be retrieved from the DXF objects whenever possible. Otherwise default colors will be applied. |
| **Use standard font size for texts** | If checked, imported texts will get the standard Draft Text size, instead of the size they have in the DXF document. |
| **Join geometry** | If checked, FreeCAD will try to join coincident objects into wires. Note that this can take a while! |
| **Render polylines with width** | If checked, if polylines have a width defined, they will be rendered as closed wires with the correct width. |
| **Create sketches** | If checked, the legacy importer will attempt to create Sketcher objects instead of Draft or Part objects. This overrides the 'Import As' setting. |
| **Treat ellipses and splines as polylines** | The export of ellipses and splines is poorly supported. Use this option to export them as polylines instead. |
| **Maximum spline segment** | Maximum length of each of the polyline segments. '0' treats the whole spline as a straight segment. |
| **Export 3D objects as polyface meshes** | If checked, all objects containing faces will be exported as 3D polyfaces meshes. |
| **Export TechDraw Views as blocks** | If checked, TechDraw Views will be exported as blocks. This might fail for post DXF R12 templates. |
| **Project exported objects along current view direction** | If checked, the exported objects will be projected to reflect the current view direction. This option only works if the legacy Python exporter is used. |

### IFC

Industry Foundation Classes (IFC) is a wide spread format to exchange data between BIM applications. It is used in architecture and engineering.

Note for Linux users: To handle this file format FreeCAD requires the IfcOpenShell module.

#### IFC Import

On this page you can specify the following:

| Name | Description |
|---|---|
| **Show debug messages** | Shows verbose debug messages during import and export of IFC files in the Report View. |
| **Create clones when objects have shared geometry** | IFC objects can share a same geometry definition between several objects, only their placement is different. When this option is enabled, clones are used to achieve the same result in FreeCAD. One object is the base object, the others are clones. |
| **Number of cores to use (experimental)** | Specify the number of CPU cores to use for IFC import. The maximum number should be smaller than the number of actually available cores. Use **0** to disable this feature. |
| **Import arch IFC objects as** | Select how the arch IFC objects should be imported and created in FreeCAD: **Parametric BIM objects**, **Non-parametric BIM objects**, **Simple Part shapes**, **One compound per floor**, **Do no import BIM objects**. |
| **Import structure IFC objects as** | Select how the structural IFC objects should be imported and created in FreeCAD: **Do no import BIM objects**, **Simple Part shapes**, **One compound for all**, **Do no import structural objects**. |
| **Root element** | Only subtypes of the specified element will be imported. Keep the predefined element IfcProduct to import all building elements. |
| **Separate openings** | If checked, openings will be imported as subtractions, otherwise wall shapes will already have their openings subtracted. |
| **Detect extrusions** | If checked, the importer will try to detect extrusions. Note that this might slow things down. |
| **Split multilayer walls** | Splits walls made of multiple layers. |
| **Prefix names with ID number** | If checked, object names will be prefixed with the IFC ID number. |
| **Merge materials with same name and same color** | If several materials with the same name are found in the IFC file, they will be treated as one. |
| **Import Ifc properties in spreadsheet** | If checked, each object will have their IFC properties stored in a spreadsheet object. |
| **Allow invalid shapes** | If unchecked invalid shapes are not imported. |
| **Exclude list** | A comma-separated list of IFC entities to be excluded from imports. |
| **Fit view while importing** | Fit view during import on the imported objects. This will slow down the import, but one can watch the import. |
| **Import full FreeCAD parametric definitions if available** | Creates a full parametric model on import using stored FreeCAD object properties. To get the FreeCAD properties, the model must have been exported using the option **Export full FreeCAD parametric model**. |
| **Replace 'Project', 'Site', 'Building' and 'Storey' with 'Group'** | If checked, groups will be used to replace the mentioned objects. |

#### IFC Export

On this page you can specify the following:

| Name | Description |
|---|---|
| **Export type** | Select how the model should be exported: as **Standard model**, **Structural Analysis**, or **Standard + structural**. |
| **Force export as Brep** | Some IFC viewers don't like objects exported as extrusions. Use this to force all objects to be exported as BREP geometry. But avoid exporting as Brep if possible as this makes objects non-parametric. |
| **Use DAE triangulation options** | Use triangulation options set in the DAE options page. |
| **Join coplanar facets when triangulating** | Curved shapes that cannot be represented as curves in IFC are decomposed into flat facets. If this is checked, some additional calculation is done to join coplanar facets. |
| **Store IFC unique ID in FreeCAD objects** | When exporting objects without a unique ID (UID), the generated UID will be stored inside the FreeCAD object for reuse the next time the object is exported. This leads to smaller differences between file versions. |
| **Use IfcOpenShell serializer if available** | IFCOpenShell is a library for IFC files. Its *serializer* functionality can produce valid IFC geometry from OCC shapes. Note that this is still an experimental feature. |
| **Export 2D objects as IfcAnnotations** | If checked, 2D objects will be exported as IfcAnnotation. |
| **Export full FreeCAD parametric model** | If checked, all FreeCAD object properties will be stored inside the exported objects, allowing to recreate a full parametric model on reimport using the option **Import full FreeCAD parametric definitions if available**. |
| **Reuse similar entities** | If checked, similar entities will be used only once in the file if possible. This can reduce the file size a lot, but will make it less easily readable. |
| **Disable IfcRectangleProfileDef** | Whenever possible, IFC objects that are extruded rectangles will be exported as IfcRectangleProfileDef. For applications that have problems importing these entities, select this option to ensure that all profiles are exported as IfcArbitraryClosedProfileDef instead. |
| **Auto-detect and export as standard cases when applicable** | Some IFC types such as IfcWall or IfcBeam have special standard versions like IfcWallStandardCase or IfcBeamStandardCase. If this option is selected, FreeCAD will automatically export such objects as standard cases when the necessary conditions are met. |
| **Add default site if one is not found in the document** | When exporting an IFC file, if no site is found in the FreeCAD document, a default one is added. A site is not mandatory according to the IFC standard, but it is common practice to have at least one in the file. |
| **Add default building storey if one is not found in the document** | When exporting an IFC file, if no building storey is found in the FreeCAD document, a default one is added. A building storey is not mandatory according to the IFC standard, but it is common practice to have at least one in the file. |
| **IFC file units** | Select which units will be used when exporting IFC files. |
| **Add default building if one is not found in the document** | When exporting an IFC file, if no building is found in the FreeCAD document, a default one is added. **Warning**: The IFC standard asks for at least one building in each file. By turning this option off, you will produce a non-standard IFC file. However, at FreeCAD we believe having a building should not be mandatory, and this option is there to have a chance to demonstrate our point of view. |
| **Export nested groups as assemblies** | In FreeCAD, it is possible to nest groups inside buildings or storeys. If this option is disabled, FreeCAD groups will be saved as IfcGroups and aggregated to the building structure. Aggregating non-building elements such as IfcGroups is however not recommended by the IFC standards. It is therefore also possible to export these groups as IfcElementAssemblies, which produces an IFC-compliant file. However, at FreeCAD, we believe nesting groups inside structures should be possible, and this option is there to have a chance to demonstrate our point of view. |

### IGES

The Initial Graphics Exchange Specification (IGES) file format is a file format that allows the digital exchange of information among CAD systems. After publication of the STEP file format, IGES development was stopped in 1996, but it is still supported by many CAD programs. IGES files have the .iges or .igs extension.

This page is only shown if the Part Workbench, PartDesign Workbench, or OpenSCAD Workbench has been loaded in the current FreeCAD session.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Units for export of IGES** | Select what unit will be used when exporting IGES files. |
| **Write solids and shells as** | Select how solids and shells should be output. If **Groups of Trimmed Surfaces (type 144)** is selected, they will be exported as trimmed surfaces. If **Solids (type 186) and shells (type 514) / B-rep mode** is selected, solids will be exported as manifold solid B-Rep objects, shells as shells. |
| **Skip blank entities** | If checked, blank entities will not be imported. |
| **Company** | If not empty, the entered text will be used in the IGES file header for the company. |
| **Author** | If not empty, the entered text will be used in the IGES file header for the author. |
| **Product** | If not empty, the entered text will be used in the IGES file header for the product. |

### INP

INP is the input file format for the FEM software Abaqus. It is used for the CalculiX solver in the FEM Workbench.

This page is only shown if the FEM Workbench has been loaded in the current FreeCAD session.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Which mesh elements to export** | Select which mesh elements should be exported. If **All** is selected, all elements will be exported. If **Highest** is selected, only the highest elements will be exported. This means volumes for a volume mesh and faces for a shell mesh. If **FEM** is selected, only FEM elements will be exported. This means only edges not belonging to faces and faces not belonging to volumes. |
| **Export group data** | If checked, mesh groups are exported too. Every constraint and, if there are different materials, material consists of two mesh groups, faces and nodes where the constraint or material is applied. |

### Mesh Formats

Meshes are a special type of 3D object, composed of triangular faces connected by their vertices and edges. They are widely used for additive manufacturing. FreeCAD provides the Mesh Workbench to create and handle meshes. FreeCAD supports several mesh file formats.

This page is only shown if the Mesh Workbench has been loaded in the current FreeCAD session.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Maximum mesh deviation** | Specification of the maximal deviation between the mesh and the object. |
| **Export AMF files using compression** | If checked, ZIP compression is used when writing a mesh file in AMF format. |
| **Export 3MF as model type** | If checked, meshes are always exported as model type in 3MF format, even if they are not a solid. |
| **Width** | Width of Asymptote page. |
| **Height** | Height of Asymptote page. |

### OCA

The OCA file format is a community project to create a free, simple and open CAD file format. OCA is largely based on the GCAD file format generated by gCAD3D. Both formats can be imported in FreeCAD and the OCA files exported by FreeCAD can be opened in gCAD3D.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Import OCA areas** | If checked, the areas (3D faces) will be imported too. |

### PDF

introduced in 1.1

On this page you can specify the following:

| Name | Description |
|---|---|
| **PDF version** | This is the PDF version FreeCAD will use to export PDF file. |

### SH3D Import

introduced in 1.1

On this page you can specify the following:

| Name | Description |
|---|---|
| **Show this dialog when importing** |  |
| **Debug geometry** | DEBUG: keeps the construction geometry in the active document. Useful when debugging a failed document. |
| **Merge into existing documents** | Merges imported element with existing FreeCAD object. |
| **Doors and Windows** | Whether to import the models's doors and windows. |
| **Furnitures** | Whether to import the models's furnitures. |
| **Create Arch:Equipment** | Whether to create Arch:Equipment for each furniture define in the model (NOTE: this can negatively impact the import process speed) |
| **Join Arch:Wall** | Whether to join the different Arch:Wall together. |
| **Lights (requires Render)** | Whether to import the model's lights. Note that you also need to import the model's furnitures. |
| **Camera (requires Render)** | Whether to import the model's camera. |
| **Create render project** | Creates a default Render project with the newly created site (requires the Render workbench to be installed). |
| **Default floor color** | This color might be used when a room does not define its own color. |
| **Default ceiling color** | This color might be used when a room does not define its own color. |
| **Create IFC project** | Creates a default IFC project with the newly created site. |
| **Create ground level mesh** | Creates a mesh to represent a default ground level. |
| **Default ground color** | This color might be used when the environment does not define a color for the ground. |
| **Default sky color** | This color might be used when the environment does not define a color for the sky. |
| **Decorate surfaces** | Creates face binders and baseboards for walls, and floors and ceilings for rooms. |
| **Default Furniture color** | This color might be used when a furniture does not define its own color. |
| **Fit view while importing** | Fit view while importing. |

### STEP

The Standard for The Exchange of Product model data (STEP) file format is an ISO standard for the computer-interpretable representation and exchange of product manufacturing information. STEP is commonly used to exchange 3D data between CAD software. STEP files have the .step or .stp extension. For compressed files the .stpz extension is used.

This page is only shown if the Part Workbench, PartDesign Workbench, or OpenSCAD Workbench has been loaded in the current FreeCAD session.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Write out curves in parametric space of surface** | If checked, parametric curves (curves in parametric space of surfaces) will be written into the STEP file. Unchecking the option can be helpful to minimize the size of the resulting STEP file. |
| **Export invisible objects** | Uncheck this to skip invisible object when exporting, which is useful for CAD applications that do not support invisibility STEP styling. |
| **Export single object placement** | Check this option to keep the placement information when exporting a single object. Please note that when re-importing the STEP file, the placement will be encoded into the shape geometry, instead of keeping it inside the Placement property. |
| **Use legacy export function** | Use the legacy export function. |
| **Units for export of STEP** | Select which units will be used when exporting STEP files. |
| **Scheme** | Select the STEP application protocol (AP) to be used for the export. **AP 203** is the protocol for configuration controlled 3D designs of mechanical parts and assemblies. **AP 214** is the protocol for core data for automotive mechanical design processes. **AP 242** was created by merging AP 203 and AP 214. In addition, AP 242 Edition 1 contains major extensions and significant improvements for: 3D dimensioning and tolerancing, Kinematics and Tessellation. |
| **Enable STEP Compound merge** | If checked, a compound merge will be done during file reading. This is slower but results in higher details. |
| **Use LinkGroup** | Select this to use App::LinkGroup group containers instead of App::Part group containers. |
| **Import invisible objects** | Select this to import invisible objects. |
| **Reduce number of objects** | Reduce the number of objects using Link arrays. |
| **Expand compound shape** | Expand compound shapes with multiple solids. |
| **Show progress bar when importing** | Show a progress bar when importing. |
| **Ignore instance names** | Do not use instance names. Useful for some legacy STEP files with non-meaningful auto-generated instance names. |
| **CodePage** | The encoding of STEP files can be specified here. |
| **Mode** | Select the required document structure. **Single document** **Assembly per document** **Assembly per document in sub-directory** **Object per document** **Object per document in sub-directory** |
| **Company** | If not empty, the entered text will be used in the STEP file header for the company. |
| **Author** | If not empty, the entered text will be used in the STEP file header for the author. |
| **Product** | If not empty, the entered text will be used in the STEP file header for the product. |

### SVG

Scalable Vector Graphics (SVG) is a vector image format for two-dimensional graphics. A vector image can be scaled to any size without losing its shape or details. An SVG image can be converted to bitmap formats like PNG or JPEG for printing.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Import style** | Select how SVG object colors and line widths will be imported. If **Use default style from Part/PartDesign** is selected FreeCAD will use its default color and line width. If **Use original SVG style** is selected FreeCAD will use the color and linewidth from the SVG objects. |
| **Disable units scaling** | If checked, no unit conversion will occur. One unit in the SVG file will translate as one millimeter. |
| **Add wires for invalid faces**introduced in 1.1 | If face generation results in a degenerated face, a raw wire from the original shape is added. |
| **Apply cuts**introduced in 1.1 | Check to cut shapes according to the even/odd SVG fill rule. |
| **Coordinate precision (crucial for detecting closed paths)**introduced in 1.1 | The number of decimal places used in internal coordinate operations (for example 3 = 0.001). The optimal value depends on the absolute size of the import. Typical values are between 1 and 5. |
| **Maximum deviation for approximation of complex curves**introduced in 26.3 | Maximum deviation for the approximation of ellipses, hyperbolas, parabolas, and Bézier and B-spline curves to arcs and lines. Can be useful for the CAM Workbench. Set to zero to disable approximation. |
| **Export style** | Select how Sketches are exported to SVG. If **Translated (for print & display)** is selected, SVG objects are encapsulated in a group that is scaled and moved to the correct place in the SVG document to fit into a printable area. If **Raw (for CAM)** is selected, SVG objects are placed as they are - at the same coordinates as in the FreeCAD model (1:1 export). |
| **Convert white line color to black** | If checked, all white lines will appear in black in the SVG for better readability against white backgrounds. |
| **Maximum segment length for discretized arcs** | Versions of Open CASCADE older than version 6.8 don't support arc projection. In this case arcs will be discretized into small line segments. This value is the maximum segment length. |

### VTK

The Visualization Toolkit (VTK) is an open-source, freely available software system for 3D computer graphics, image processing and visualization. VTK files are used by the FEM Workbench for the post processing of simulation results.

This page is only shown if the FEM Workbench has been loaded in the current FreeCAD session.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Which object to import into** | Select which objects should be imported and how. If **VTK result object** is selected, a FreeCAD FEM VTK result object will be imported (equals to the object which was exported). If **FEM mesh object** is selected, the results in the VTK file will be omitted, only the mesh data will be imported and a FreeCAD FEM mesh object will be created. If **FreeCAD result object** is selected, the imported data will be converted into a FreeCAD FEM Result object. **Note:** this setting needs the exact result component names and thus it only works properly with VTK files exported from FreeCAD. |
| **Mesh elements to export** | Mesh element level to export. |

### WebGL

introduced in 1.1

On this page you can specify the following:

| Name | Description |
|---|---|
| **Use custom export template** | A custom WebGL HTML template is used for export. Otherwise, the default template will be used. |
| **Path to template** | The path to the custom WebGL HTML template. |

Preferences Editor Start up and Configuration Index User documentation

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
