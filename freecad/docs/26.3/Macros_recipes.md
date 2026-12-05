# Macros recipes
<!-- source: https://wiki.freecad.org/Macros_recipes | version: 26.3 | category: User_Documentation -->

This page lists macros that can add functionality to a FreeCAD installation.

If you have written a macro and want to include it in one of the categories on this page, then go to Macro documentation to learn more about properly documenting a macro.

## Categories

###  3D View operations

- Macro Align Face Object to View: This macro aligns the current view to a selected face.

- Macro Align View to Face: This macro aligns the current view to a selected face.

- Macro Copy3DViewToClipboard: Copy contents of 3DView resized 640, 480 px to clipboard.

- Macro FCCamera: This macro can rotate the screen in a defined angle and the defined axis and creates a plane to face the screen to create a form in the specified plane positions the selected face facing the screen, to detect the position of the camera.

- Macro Mouse Cross: This small macro turns the arrow of the mouse in a precision cross.

- Macro Rotate View: This macro rotates the current view by 90° to the left. Only works if you are in XY (top) view.

- Macro Rotate View Free: This macro is used in the Python console and rotates the current view in the angle and plane given.

- Macro Rotate ViewAxonometric: This macro rotates the current view in View Axonometric.

- Macro Screen Wiki: This macro allows to save the 3D view in the desired format. The 3D view or the full 3D window of FreeCAD takes the desired dimensions.

- Macro Snip: Easily post screenshots to the FreeCAD forum.

- Macro View Rotation: Provides a GUI to permit rotation of view by precise amounts in all three directions.

- Macro Zoom 1:1: 1:1 Zoom so objects appear their actual size on the screen.

###  Animation

- Macro Animated Constrain: Animate angle constrain in sketcher.

- Macro Animator: Animate your model by animating its properties with this feature Python object.

- Macro Assembly: Assembly animate.

- Macro Constraint Draft: Simple example animation Draft wires by use the Expressions for associate many wires and simulate or verify the movement. Here the circle rotation create the movement for all objects connected (This macro run with FreeCAD version 0.16).

- Macro crank simul: Rotation rod and piston.

- Macro hinge: Open and close hinge.

- Macro Spring: Simulation of one spring.

###  Assembly Workbench

- Macro Move Assembly: Move an Assembly using a simple control panel.

###  Code and scripting

- FreeCAD Manual Converter: Python script that automatically generates PDF and EPUB versions of the FreeCAD Manual.

- Macro Build Utility: This macro provides a utility to assemble a project from sub-project files using the Merge Project facility.

- Macro clone explicit: Creates a copy of each selected object and sets its properties to an expression linking to the original object, making it an explicit and editable clone.

- Macro Editor Assistant: Extends the capabilities of FreeCAD's integrated Python editor.

- Macro Global Variable Watcher: This macro facilitates the user selecting global variables and monitoring their values.

- Macro MessageBox: Shows how to give information to the user through the GUI.

- Macro Packages: Pip frontend for installing pypi packages into the FreeCAD environment.

- Macro Print SceneGraph: Prints the SceneGraph.

- Macro Python Assistant Window: This macro provides a cut/copy/paste workspace for Python code, it is segmented so different sections can be selected and it is persistent between FreeCAD sessions.

- Macro ZTest Over 128: This macro is only used by programmers Test characters ASCII over 127.

- Qt Example: Example of using Qt commands, their connections, extraction and data assignment.

- scanObjects: Inspection tool for FreeCAD macro development and project debug.

- Macro TNP Solution: A basic example of how the Topological Naming Problem can be solved. The macro is intended for programmers only.

###  Conversion

- Macro 3DXML import: Imports a 3DXML-ascii file into FreeCAD, limited functionality.

- Macro Batch export to mesh: Helps batch exporting STL and OBJ files. It adds a GUI for speeding up the conversion and file saving of selected objects.

- Macro Compound Plus: Draft command set in a small macro for the 2D sketch example: work with the DXF files.

- Macro Creating faces from a DXF file: This macro create face from a DXF file, the "Layer" are recognized separate and trained in groups.

- Macro DeepCopy: Make a compound out of a part with a copy of all its shapes.

- Macro DXF to Face and Sketch: This macro converts selected elements of imported DXF file to face and sketch.

- Macro Dxf To Shape: Macro utility for create unique wire with many wires, the type wire created is selected to MakeWire, Bspline, BsplineCurve, BsplineCurve + Arc, Polygon, Bezier curve.

- Macro Extract Wires from Mesh: Extracts boundary wires from selected meshes.

- Macro FaceToSketch: Converts the selected Face to a single Sketch without constraints.

- Macro FCBmpImport: Import Black and White BMP images into FreeCAD as sketch, wire, or solid or Grayscale BMP for lithophanes.

- Macro FCWire To Volume: This macro create boolean operation with the objects selected just select the wires give the thickness and click "Create".

- Macro Iges PyImporter: Imports an iges file with entity 128, for example an iges-file from FreeShip, into FreeCAD.

- Macro MeshToPart: Converts selected meshes to parts.

- Macro MultiCopy: MultiCopy allows the duplication (copy and paste) of multiple FreeCAD objects that can be labelled sequentially and in a custom manner.

- Macro PartToVRML: Converts selected parts to VRML meshes for small size and faster loading (VRML models Kicad and Blender compatible).

###  Draft Workbench and 2D

- Macro Align Camera to Working Plane: This macro aligns the camera to the current Draft Working Plane.

- Macro Align Working Plane to Camera: This macro moves the current Draft Working Plane to the center of the current view.

- Macro Draft Circle 3 Points: Creates a circle from 3 selected points 2D orthogonal.

- Macro Draft Circle 3 Points 3D: Creates a circle from 3 selected points in the space 3D.

- Macro Draft Circle Tangent: Makes tangents to Draft circles.

- Macro EdgesToArc: Converts the selected Edges to a circular Arc if possible. Useful for restoring discretized arcs.

- Macro Ellipse-Center+2Points: Makes an ellipse by selecting three points (in this order): center, major radius and minor radius.

- Macro FC Convert Lines: This macro convert the object line, wire in line Dash, DashDot, DashDotDot, ZigZag and Hand with the dimensions given.

- Macro Make Arc 3 Points: Creates a arc from 3 selected points.

- Macro Make Circle 3 Points: Creates a circle from 3 selected points, the points can be objects.

- Macro Rectellipse: Creates a parametric rectellipse.

###  Fem Workbench

- Macro export transient FEM results: This macro exports multiple FEM result objects from a transient analysis to the VTK format and generates a PVU file which can be used to load the results directly into ParaView for post-processing.

###  Gui

- Macro GuiResetToolbars: This macro resets the position of the toolbars.

- Macro MacroMenu: Add the macros found in the macros folder to the Macros menu of FreeCAD.

- Macro SplitPropEditor: Temporarily split the property editor from the combo view to a separated dock widget.

- Macro Toggle Panels Visibility: This macro toggles the visibility of various supporting panels in FreeCAD, allowing the main window to be viewed with all available screen space.

- Macro MacroToolbarManager: Easily manage custom macro toolbars, allows to create, rename, and delete toolbars, add and remove the macros, edit shortcuts and icons, even includes a simple xpm icon maker tool.

###  Info and measurements

- Macro BoundingBox Tracing: This macro red trace (editable) around the BoundingBox with 6 rectangles.

- Macro CenterFace: This macro red trace (editable) the center face (mass) with 1 point and print the coordinates.

- Macro CenterOfMass: Gives the total mass and the center of mass of multiple objects selected with the density chosen.

- Macro cross section: Displays an interactively slidable cross-section.

- Macro DatumPlaneLocalAxis: Adds small colored local X, Y and Z axes to selected datum planes in the 3D View.

- Macro Delta xyz: Gives the Delta values and the distance between 2 points.

- Macro Dump Objects: This macro generates a listing of all objects in the current document - the list can be in a window or on the Report view.

- Macro FC element selector: This macro display all elements below cursor same "Macro Mouse over cb" with GUI (elements covered by other elements will also be displayed).

- Macro FCInfo: Gives a series of information about the selected shape and can display a conversion of length, inclination (degrees, radian, grade) shape, surface, volume and the weight of the form in the density selected in various international and Anglo-Saxon units.

- Macro FCInfo ToolBar: Gives a series of information about the selected shape as FCInfo in a mini ToolBar.

- Macro FCInfoGlass: Gives a series of information about the selected shape and displayed in screen 3D.

- Macro FCInfoToMouse: Provides coordinate, length, and angle information in real time in an annotation next to the mouse pointer in the 3D view.

- Macro FCTreeView: Macro for list all objects in the project in one list without hierarchy, options sort by name, label, visibility, group, by length option search by name, label... without case sensitive or with case sensitive and select all objects displayed in the macro window.

- Macro HighlightCommon: Highlight common parts.

- Macro HighlightDifference: Compute the difference between two shapes.

- Macro MeasureCircle: Compute the radius of a circle by 3 points or a circular edge.

- Macro Mouse over cb: This macro display all elements below cursor (elements covered by other elements will also be displayed).

- Macro Normal Vector: Get the normal vector of a preselected face.

- Macro ObjectInfo: User-friendly "Info" module created by a FreeCAD user.

- Macro SimpleProperties: Display in a concise way basic physical properties of an object (volume, bound box dimensions, ...).

###  Libraries

- Macro BOLTS: The aim of BOLTS is to build a free and open-source standard parts library for CAD applications.

- Macro PartsLibrary: Starts the Parts library browser.

- Macro screw maker1_2: This macro creates a screw with or without thread, according to ISO standards (screw_maker1_6.py.zip with Pyside support). (Screw Maker 2.0 - new version!)

###  Mathematical functions

- Macro Draw 2D Function: Draws a function described by an equation z=F(x).

- Macro Draw Parametric 2D Function: Based on the above macro, but for parametric and optionally polar.

- Macro Parametric Curve FP: Feature Python update of Macro 3D Parametric Curve.

###  Object creation

- Macro AeroFoil: AeroFoil creates airfoil curves and faces using pre-defined models, algebraic functions, and DAT or CSV Files.

- Macro Airfoil Import & Scale: Imports and scales a .dat airfoil to desired chord length.

- Macro Apothem Based Prism GUI: A GUI dialog that creates an Apothem, (inradius) Based Prism from user input.

- Macro BSurf from grid: Makes a B-spline surface through a grid of points.

- Macro Circle: Create a circle or arc giving radius, diameter, circumference, area, startangle, endangle, arc, anglecenter, cord, arrow, center (point) on choice (same above without GUI).

- Macro CirclePlus: Create a circle or arc giving radius, diameter, circumference, area, startangle, endangle, arc, anglecenter, cord, arrow, center (point) on choice (same below but with GUI) plus create sector and face.

- Macro CSV2Objects: Generate large batches of 3D text objects from CSV files, mapped to sketch guide lines.

- Macro Cut Circle: Cut a circle or arc and create x arcs, giving the number of cut.

- Macro Cut Line: Cut a line and create x points, giving the number of points, create line or not, create points or not, create bicolor or not on choice.

- Macro DXF to 3D Converter: Automated tool to convert DXF profiles into 3D objects by defining a custom length.

- Macro FCCamGroover: Creates grooved cylinder for cam.

- Macro FCCircularText: This macro create a text around a cylinder.

- Macro FCHoneycombMaker: Creates parametric honeycomb grid.

- Macro FCSpring Helix Variable: This macro creates one spring truncate, the troncature is adjustable on the all coil to choice.

- Macro FCSpring On Surface: This macro creates one spring (helix) on the surface of the object (solide).

- Macro Geodesic Dome: This macro creates a geodesic dome shell.

- Macro Guitar fretboard: Guitar Fretboard Maker.

- Macro Guitar Nut: Guitar Nut Maker.

- Macro Half turn stairs: Creates a half turn (left/right) stair from a Data-file.

- Macro Half-Hull Model: This macro generates both three dimensional half-hull and full-hull models from a series of 2D line drawings.

- Macro HilbertCurve: Creates an Hilbert curve wire in 2 or 3 dimensions with many iterations.

- Macro Honeycomb: Creates a feature Python Honeycomb object compatible in and out of PartDesign.

- Macro ImportAirfoil: Airfoil coordinates import, then scale the airfoil, rotate, translate in the plane, translate along the span, select the plane and the main axis, and turn the geometry into a sketch.

- Macro Intersection: Finds the intersection between 2 or 3 selected edges/faces, works with Datum Planes and Datum Lines also. Creates a parametric feature Python object containing the shape of the intersection.

- Macro Line Length: Create a line giving coordinate XYZ length and angle to plane X Y.

- Macro Loft: Create a loft with a list of wire (specially created for Macro Texture).

- Macro Place Image: Creates an ImagePlane and aligns it to an existing Draft Rectangle.

- Macro Points to Splines: Creates splines from Points object sections.

- Macro Polyhedrons: This macro creates parametric polyhedrons (dodecahedron, icosahedron, tetrahedron, ...). Customizable via radius or side.

- Macro Pyramid: This macro creates a parametric pyramid. All parameters are customizable just like with Part Cone.

- Macro Repro Wire: This macro creates a copy of a selected object or sub-object.

- Macro Site From Contours: Creates an Arch Site from a series of contour lines.

- Macro Solid Sweep: Creates a solid by sweeping a 2D profile along a trajectory previously selected in the 3D view. The 2D elements can be created through the regular tools in FreeCAD's GUI.

- Macro Stairs: Create stair helix, create your stair nosing select and run the macro.

- Macro TimingGear: This macro creates GT2/GT3/GT5 timing gears to be used with timing belts.

- Macro Triangle AH: This macro creates a triangle by giving the head angle and the height of the triangle (the head of the triangle is positioned to the xyz coordinates 0.0).

- Macro WireXYZ: This macro creates a Wire with the coordinates extracted from a file. The coordinates X Y Z are separated by a space.

###  Object transformation

- Macro Align Object BoundBox Center: Aligns 2 (or more) objects by the center of their bounding boxes.

- Macro Align Object to View: This macro align the selected object to the current View and set the coordinates Placement of the camera.

- Macro ArrayCopy: Copies the selected object several times, on an array grid.

- Macro Bevel: Bevels selected vertices, creates parametric feature Python object, compatible with all solids (except with round edges) including features in Part Design bodies.

- Macro Center Align Objects with Faces or Edges: This macro covers the following constraints: Concentric constraint among non cylindrical parts; and Constraint on center Faces and/or Edges. It works also with the new Body and App::Part containers, as well as with STEP hierarchy.

- Macro CloneConvert: Creates a clone of the object and the converted in the chosen position and size (inch, mm, m, µm...). The base object is recognized in mm (FreeCAd base).

- Macro Connect And Sweep: This macro easily creates a connection between two objects, an object and a point or between two points or the selected line, wire, edge (the center of the objects are the starting and ending points of the sweep) can be selected form a configurable ellipse polygon circle.

- Macro Express Placement: Display and quickly edit a selected object's placement coordinates directly or via expressions.

- Macro FlattenWire: Flattens draft wires that are not planar to their median Z coordinate.

- Macro FlattenWire3Points: Flattens draft wires that are not planar to a plane defined by 3 points.

- Macro HealArcs: Sometimes arcs are transformed into BSplines, for example when scale operations have been applied to them. This macro recreates valid arcs from them. Useful before exporting to dxf.

- Macro JointWire: Allows to find and joint all non connected edge to the closest non connected one using a line.

- Macro magicAngle: Small GUI for the Draft.rotate function. Allows to rotate panels and even other more complicated objects, like construction profiles.

- Macro MatrixTransform: Apply linear space transformations to distort shapes. E.g., non-uniform scaling, shearing, mirroring, axes swapping.

- Macro MeshResetOrigin: Macro that consolidates Mesh transformations by resetting each selected mesh's origin to the document (world) origin.

- Macro Move to Origin: This macro translates the Placement of an object so that a selected location becomes its new origin.

- Macro MultiCuts: This macro improves boolean cut hierarchy by automatic labeling and using copies for cut.

- Macro Overlap: Boolean operation. Similar to Part Common, but with custom overlap count threshold (parametric).

- Macro Parametric Defeaturing: Macro that provides parametric defeaturing inside and outside the PartDesign Workbench.

- Macro Perpendicular To Wire: This macro positions an object perpendicularl to a selected wire.

- Macro PlacementAbsolufy: Reset Part containers to global origin while maintaining objects absolute position.

- Macro Remove parametric history: Removes all parametric associativity from an object, leaving it as a "dumb" shape.

- Macro Rotate To Point: Macro to rotate an object around the center of its boundbox, its center of mass, or the last clicked point.

- Macro Section: Alternative implementation of Part Section tool, more suitable for making sweep paths (parametric).

- Macro Sheet Metal Unfolder: Creates an unfolded part from a sheet-metal-part.

- Macro SheetMetalStitchCut: Creates evenly spaced stitch cuts along a selected line in a sketch, with configurable spacing and cut width, to prepare sheet-metal patterns for hand folding.

- Macro StraightenObject: Re-align object(s) with FreeCAD coordinate system according reference face/edge.

- Macro SuperWire: Forces the creation of a Wire from lines and arcs that don't necessarily touch each other. Use this if normal wire operation fails.

- Macro WireFilter: Filter wires from a sketch to only use certain ones, also 2D offsets, scales, rearranges wire order.

###  Object visibility, view properties and textures

- colorManager: Allows to set face colors for all objects from a spreadsheet. Also you can browse colors for a manually selected face or object and see the effect in the 3D model in real-time.

- Macro Colorize: Easily set colors of faces, edges, and vertices, including individual transparency levels.

- Macro EasyReflector: Easily managed textures with a parametric feature python object that persists between FreeCAD and Document sessions.

- Macro Hidden Alls objects: This macro check hidden all object in the document (Visibility=False).

- Macro Texture: Create a project from a bmp image to create a texture easily.

- Macro Texture Objects: This macro allows you to temporarily put a texture image on the selected objects.

- Macro Toggle Drawstyle: This macro toggles the Drawstyle of the selected object.

- Macro Toggle Drawstyle Optimized: This macro toggles the Drawstyle of the selected object (same as Macro Toggle Drawstyle above but optimized for all languages).

- Macro Toggle Visibility: Set of three macro, macro **1:** hidden the objects not selected, macro **2:** displayed alls objects, macro **3:** hidden alls objects.

- Macro Toggle Visibility2 1-2: Set of two macro, macro **1:Macro_Toggle_Visibility2_1-2** hidden the objects not selected, macro **2:Macro_Toggle_Visibility2_2-2** displayed alls objects, macro with the original visibility.

- Macro Toggle Visibility2 2-2: Set of two macro, macro **1:Macro_Toggle_Visibility2_1-2** hidden the objects not selected, macro **2:Macro_Toggle_Visibility2_2-2** displayed alls objects, macro with the original visibility.

- Macro Visible Alls objects: This macro check visible all object in the document (Visibility=True).

- Macro Visibility Manager: Manage visibility of document objects by type or individually.

- setTextures: Allows to permanently store the URL of textures in a FreeCAD project and load stored textures.

###  PartDesign Workbench

- Macro PDWrapper: Encapsulates non-PartDesign solids for use in PartDesign Bodies, and more.

###  Printer 3D

- Macro 3d Printer Slicer: Exports current design to slicer software or CAM software.

- Macro 3d Printer Slicer Individual Parts: This code, when run, will export the visible bodies at the top level (bodies deeper in the tree will be ignored) of the currently open design to individual STL files, and open them it in the slicing software that you use. This macro will look for Cura as the default but you can change it to any other slicer by changing the SLICERAPP variable in the source code.

- Macro 3D Printer 3mf Workflow: Macro exporting smooth 3MF files and preserving all slicer print settings, with automatic workflow to your preferred slicer.

- Macro 3D Printer Workflow: Macro that creates an stl file with perfect rounding, i.e. without visible facets, from selected objects. It also allows to launch programs of your choice. For example to automate the FreeCAD → Slicer → printing workflow.

- Macro Assemblage Imprimante 3D: Simulation of movements of a 3D printer.

###  Raytracing

- Macro Z Height Map: Makes a grayscale heightmap in Z.

###  Spreadsheet Workbench

- Macro Alias For Table For Object: Automatically creates aliases in a two-dimensional table using the names of the rows and columns. A second function can create a link between a cell and a property value of an object. Just place the name of the relevant object in the column and the name of the property in the row.

- Macro ConstraintToAlias: Allows to create a spreadsheet or add an alias to an existing spreadsheet from within the open sketch editor.

- Macro EasyAlias: Quickly create aliases in FreeCAD Spreadsheet workbench. It uses the labels from one column to create aliases for adjacent cells in the next column to the right, e.g. labels from Column A become aliases for the cells in Column B.

- Macro FCSpreadSheet Extract: This macro save the data in a csv file with the formula or in a xml file.

- Macro FindAliasReferences: Find all the expressions in open documents that contain the alias, or if the alias is not defined, then the value in the spreadsheet's selected cell(s).

- Macro Sketch Constraint From Spreadsheet: Quickly add a fully dynamic length constraint to a sketch element using a spreadsheet cell alias or address, or link spreadsheet values to object properties. The macro can also create aliases automatically.

- Macro Spreadsheet Dependency Inspector: Displays, for a selection of spreadsheet cells, all dependencies between spreadsheet cells and even between cells and object properties.

- Macro Spreadsheet Tools: This macro helps manage cells in the FreeCAD Spreadsheet Workbench.

- Macro Spreadsheet2html: Exports a spreadsheet as styled html. Intended as support in transfering data to office suits.

- sheet2export: Allows to export FreeCAD spreadsheet to file formats (.md, .html, .csv, .json).

###  TechDraw Workbench

- Macro TechDraw AuxiliaryView: Adds an auxiliary view to a TechDraw page.

###  Utility

- Macro Arch Axis System Repartition: This macro helps you create an Arch Axis System along a line with a set of parameters.

- Macro Convert 021: Converts a FreeCAD file saved with a post-0.21 version back to 0.21 format.

- Macro Download Classifications: Downloads a package of BIM classification systems (Masterformat, Uniformat, ...) to be used in BIM projects in FreeCAD.

- Macro Duplicate Selection: This macro testing if one selection are duplicate, select the object IN THE 3D VIEW the "ForbiddenCursor" stay if the or one selection is duplicate, the macro stay resident.

- Macro Easy cutouts for Enclosure Design: This macro makes Cutouts for Enclosures in a very handy way.

- Macro ExpandTreeItem: This macro expand selected items in the tree view. If not selection all item are expand/collapse.

- Macro findConfigFiles: Finds user config files system.cfg and user.cfg, copies folder location to system clipboard, instructs user on renaming these files in order to reset FreeCAD settings, and opens folder with default file browser.

- Macro ForceRecompute: Forces manual recompute of model.

- Macro If Selected Stay If Not Then Delete: All object not selected are deleted!

- Macro ImperialScales: Shows a list of US Imperial Arch scales list with the corresponding factor to apply to TechDraw pages or views.

- Macro merge duplicate materials: Merges materials that have the same base name (with different numeral endings like 001, 002,...) into one.

- Macro PCBWay: Sends a selected object to PCBWay for manufacturing through CNC milling, laser cutting or 3D printing.

- Macro Recompute Profiler: Measures time it takes to recompute each object in a project.

- Macro Wiki Object Properties List Generator: Generates lists of object properties for use in the FreeCAD Wiki documentation.

- Macro Wiki Object Properties List Generator Basic Version: Generates lists of object properties for use in the FreeCAD Wiki documentation.

- Macro Replace Part in Assembly: Replaces a part (simple copy) in an "Assembly" with another Part (simple copy).

- Macro Select Hovering: This macro select a choice Face, Edge, Vertex hovering by the mouse.

- Macro SelectVisible: All visible objects in the tree will be selected.

- Macro Server: Allows to remotely set spreadsheet values (even in bulk and recompute when done) and automate exports.

- Macro Shake Sketch: Shake a sketch in order to discover its unconstrained parts.

- Macro SketchUnmap: Unmap a sketch from its current support and makes its placement absolute, eventually creating a locating datum plane.

- Macro TreeToAscii: Prints model tree as "ASCII art" with custom pattern & style, and export to clipboard, file or embedded document.

- Macro Unbind Numpad Shortcuts: Rebinds standard view commands from digit keys to Ctrl+digit, so that they don't spin the view by accident when entering numbers.

- Macro WorkFeatures: Tool utility to create points, axes, planes and many other useful features to facilitate the creation of your project.

###  Wizards

- Macro Cam Cycloid: Creates a new part that has a sketch of the profile of a mechanical cam. The input is the radius, the starting-angle and the end-angle of each dwell interval of the cam. The transition intervals of the cam are calculated using the cycloidal function, and approximated by B splines.

- Macro FCGear: Additional Workbench to create different types of gears, involute gear, involute rack, cycloide gear, bevel gear.

- Macro Fonts Win10 PYMP: This little macro is dedicate to users of Windows 10. The explorer fonts for use the ShapeString is empty and this little macro can help you see easily the font to use.

- Macro GenerateDrawing: Macro for automatic drawing generation with 3 normal projections and one isometric.

- Macro GenerateViews: Macro for automatic 2D views generation with 6 normal projections and one isometric.

- Macro Geneva Wheel: Allows the user to create a Geneva wheel mechanism from scratch. Must edit values within the Macro to alter the size of the object.

- Macro Geneva Wheel GUI: A GUI front end that allows the user to create a Geneva wheel mechanism from scratch.

- Macro Heat Flow Convection Conduction: Calculates the heat flow rate in one direction due to convection and (or) conduction (when the phenomenon does not change with time). It also calculates the temperatures between the layers of the materials (e.g. in case of a double-glazed window or an insulated wall etc.).

- Macro Megaminx: Display a Megaminx and interactively do slice rotations.

- Macro PropertyMemo: This macro creates an additional Property (memo or other text) for your object (works only with Draft objects).

- Macro Rubik Cube: Display a Rubik Cube and interactively do slice rotations.

- Macro Unfold Box: Allows to unfold the surfaces of a box of any shape and to draw them on a page.

- Macro Unroll Ruled Surface: Allows to unroll ruled surfaces and to draw them on a page.

- Macro Code Colors Resistance: Create the resistance, give the value or the color code, you can also calculate the total value with a serial or parallel resistance.

###  Woodworking

- getDimensions: FreeCAD macro to get chipboards dimensions to cut (BOM, cutlist).

- Macro Cabinets32: Creates side and top/bottom walls for a cabinet with drilled holes for connection parts of manufacturer Hettich.

- Macro Joint: Creates a variety of joints, such as mortise/tenon, box joints, dovetail joints, and snap joints.

- makeTransparent: Switches all parts from non-transparent to transparent, and back, allowing you to preview pilot holes, countersinks and other joints.

## Usage

See how to install macros for a full description, and customize toolbars to add the macros to a toolbar for easy access.

Installing many macros is equivalent to installing a new workbench; see how to install additional workbenches for this information.

### Automatic installation

Use the Addon Manager in **Tools → Addon manager** to install a macro that has been included in the FreeCAD-macros repository.

### Manual installation

If the Addon Manager is not used, the macro can be installed manually.

- Copy the Python code from the corresponding macro page.
- Open the macros menu **Macro → Macros**, press Create, and give it a name.
- Paste the Python code that you copied.
- Press the Save button, and restart FreeCAD.
- To use it, open again the macros menu, select your new macro, and press Execute.

### Add a macro to a custom toolbar

- Go to **Tools → Customize**.
- In the **Macros** tab, add a new macro name, and optionally define an icon and a keyboard shortcut.
- In the **Toolbars** tab, create a new toolbar, and add your macro, taking it from the **Macros** category.
