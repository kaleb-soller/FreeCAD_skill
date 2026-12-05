# Sketcher Preferences
<!-- source: https://wiki.freecad.org/Sketcher_Preferences | version: 26.3 | category: User_Documentation -->

Switch Virtual Space Sketcher

## Introduction

The preferences for the Sketcher Workbench can be found in the Preferences Editor. In the menu select **Edit → Preferences** and then ** Sketcher**. This group is only available if the Sketcher Workbench has been loaded in the current FreeCAD session.

There are four pages: General, Grid, Display and Appearance.

Some advanced preferences can only be changed in the Parameter editor. See Fine-tuning.

## General

On this page you can specify the following:

| Name | Description |
|---|---|
| **Show section 'Advanced Solver Controls'** | If checked, the sketcher dialog will show the section *Advanced Solver Controls* to adjust solver settings. |
| **Improve solving while dragging** | If checked, a special solver algorithm will be used while dragging sketch elements. This avoids that the sketch flips around while dragging. It is an improvement for most cases, however for complex sketches this option can increase the time to solve the sketch. |
| **Auto remove redundant constraints** | If checked, new constraints that are redundant are automatically removed. |
| **Esc key can leave sketch edit mode** | If checked, the Esc key can trigger exiting sketch edit mode. The option to disable this may be useful for users who are used to pressing Esc as part of their workflow in other CAD solutions but don't necessarily want to exit a sketch. |
| **Notify about automatic constraint substitutions** | If checked, you will be informed with a dialog about constraint substitutions. For example if the endpoints of two arcs are connected with the coincident constraint and you reconnect the arcs using the tangent constraint, the coincidence constraint will be substituted by the tangent constraint and you will get a popup dialog telling you this. |
| **Unify coincident and point-on-object constraints**introduced in 1.0 | If checked, the coincident constraint tool and point-on-object constraint tool are unified in a single tool. *After changing this preference you must restart FreeCAD.* |
| **Unified tool for automatic horizontal/vertical constraints**introduced in 1.0 | If checked, the automatic horizontal/vertical constraint tool is added to the toolbar (it is always available in the menu and through its shortcut), and the horizontal constraint tool and vertical constraint tool are grouped below it in a dropdown. *After changing this preference you must restart FreeCAD.* |
| **Group the polyline and line commands**introduced in 1.1 | If checked, a command group button that contains both the polyline and line commands is shown. Otherwise, each command has its own separate button. *After changing this preference you must restart FreeCAD.* |
| **Always add external geometry as construction**introduced in 1.1 | If checked, external geometry is always added as construction geometry regardless of the current construction mode. |
| **Generate internal faces**introduced in 1.1 | If checked, closed loops will automatically generate internal faces which are selectable to be used with other tools. |
| **Dimensioning constraints**introduced in 1.0 | Specifies the dimensional constraint tools for the toolbar (all dimensional tools are always available in the menu and through their shortcuts). The options are: - **Single tool**: A combined Dimension tool for all dimensional constraints. The separate tools are grouped below it in a dropdown. - **Separated tools**: Only the separate tools. - **Both**: Both the combined Dimension tool and the separated tools. *After changing this preference you must restart FreeCAD.* |
| **Dimension tool diameter/radius mode**introduced in 1.0 | Specifies how the combined Dimension tool handles circles and arcs. Disabled if the previous preference is set to **Separated tools**. The options are: - **Auto**: First apply a radius dimension to arcs and a diameter dimension to circles. Before picking the point that will position the dimension, it is possible to switch with the M key. - **Diameter**: Always first apply a diameter dimension. Idem. - **Radius**: Always first apply a radius dimension. Idem. |
| **Scale upon first constraint**introduced in 1.1 | Specifies how automatic geometry scaling upon first dimension is performed: - **Always**: Automatic scaling upon first dimension is always performed. - **Never**: Automatic scaling upon first dimension is never performed. - **When no scale feature is visible**: Automatic scaling upon first dimension is only performed if there are no visible objects in the 3D View. |
| **On-view-parameters (OVP)**introduced in 1.0 | Specifies the visibility mode for the On-view-parameters. The options are: - **None**: On-view-Parameters are completely disabled. - **Dimensions only**: Only dimensional On-view-parameters are enabled. They are the most useful. For example the radius of a circle. - **Position and dimensions**: Both positional and dimensional On-view-parameters are enabled. Positional parameters are the position of the cursor. For example for the center of a circle. |

## Grid

On this page you can specify the following:

| Name | Description |
|---|---|
| **Grid** | If checked, a grid will be shown while the sketch is in edit mode. Used for new sketches. Is stored in the View**Show Grid** property of sketches. |
| **Grid auto-spacing** | If checked, grid spacing is automatically adapted based on the view dimensions. Used for new sketches. Is stored in the View**Grid Auto** property of sketches. |
| **Grid spacing** | The distance between two subsequent grid lines. Used as a base value if **Grid auto-spacing** is enabled. Used for new sketches. Is stored in the View**Grid Size** property of sketches. |
| **Pixel size threshold** | The grid spacing threshold in pixels. Only used if **Grid auto-spacing** is enabled. If the onscreen spacing is smaller than this value, physical grid spacing is multiplied by the **Major grid line interval** value. If the onscreen spacing is larger than the threshold value times the **interval** value, physical grid spacing is divided by the **interval** value. If the **interval** value is set to 1, 10 is used instead in these calculations. |
| **Grid transparency**introduced in 26.3 | Sets the transparency of the grid displayed while a sketch is in edit mode. Used for new sketches. |
| **Minor Grid Lines** | For minor grid lines you can specify: - **Line pattern** - **Line width** - **Line color** |
| **Major Grid Lines** | For major grid lines you can specify: - **Major grid line interval**: The number of squares between major grid lines. Set to 1 to disable major grid lines. - **Line pattern** - **Line width** - **Line color** |

## Display

On this page you can specify the following:

| Name | Description |
|---|---|
| **Font name**introduced in 26.3 | The font family used for the labels and constraints in the sketch. |
| **Font size** | The font size used for the labels and constraints in the sketch. |
| **Font preview**introduced in 26.3 | Shows a preview of the selected font. If the font does not contain all characters Sketcher needs, the missing characters are shown as well. For these characters a substitute font is used. |
| **Constraint symbol size**introduced in 1.1 | Pixel size for constraint symbols. |
| **View scale ratio** | The 3D View is scaled based on this factor. |
| **Axis transparency**introduced in 26.3 | Transparency of visible axes. |
| **Occluded axis transparency**introduced in 26.3 | Transparency of occluded axes. |
| **Segments per geometry** | Curves are approximated by polygon segments for visualization. This value defines the number of segments. The lower limit is 50 segments. Higher values refine the visualization but can lead to longer calculation times, especially for B-splines. |
| **Ask for value after creating a dimensional constraint** | If checked, a dialog will pop up to input a value for new dimensional constraints. |
| **Geometry creation "Continue Mode"** | If checked, geometry creation tools will remain active after creating an element. You can leave a tool any time by right-clicking in the sketch. |
| **Constraint creation "Continue Mode"** | If checked, constraint creation tools will remain active after creating a constraint. You can leave a tool any time by right-clicking in the sketch. |
| **Hide base length units for supported unit systems** | If checked, the length unit from the selected unit system is used but not displayed in sketch constraints. Only for supported unit systems. |
| **Show coordinates next to the cursor while editing** | If checked, cursor coordinates are displayed beside the cursor while editing a sketch. |
| **Use system decimals setting for cursor coordinates** | If checked, cursor coordinates will use the system decimals setting instead of the short form. |
| **Show dimensional constraint name with format** | If checked, the names of dimensional constraints (if available) are displayed using the given format: - **%N**: Parameter name. - **%V**: Dimension value. |
| **Show directional autoconstraint helpers**introduced in 26.3 | If checked, helper lines can be shown for tangential, parallel and perpendicular autoconstraints. |
| **Hide all objects that depend on the sketch** | If checked, all objects that depend on the sketch will be hidden when the sketch is opened. Note that this may have no effect if the **Show objects used for external geometry** and/or **Show objects that the sketch is attached to** options are selected. |
| **Show objects used for external geometry** | If checked, hidden objects used for external geometry will be shown when the sketch is opened. |
| **Show objects that the sketch is attached to** | If checked, hidden objects the sketch is attached to will be shown when the sketch is opened. |
| **Restore camera position after editing** | If checked, the camera position is moved back to where it was before the sketch was opened. |
| **Force orthographic camera when entering edit** | If checked, camera mode will be forced to orthographic when the sketch is opened. Camera mode will be restored when leaving edit mode. This preference is only available if **Restore camera position after editing** is activated. |
| **Open sketch in section view mode** | If checked, the sketch will open with 'Section View' active. |
| **Apply to Existing Sketches** | If pressed, the **Visibility Automation** settings will be applied to existing sketches too. Otherwise they will only be used for new sketches. |

## Appearance

Unless otherwise stated these preferences are only used while a sketch is in edit mode.

On this page you can specify the following:

| Name | Description |
|---|---|
| **Creating line** | The color used for sketch elements while they are being created. |
| **Coordinate text** | The color used for the coordinates displayed while creating sketch elements. |
| **Cursor crosshair** | The color used for the crosshair cursor displayed while creating sketch elements. |
| **Geometry**introduced in 1.0 | The colors used for constrained and unconstrained normal geometry. The line type and line width can also be specified. |
| **Construction geometry** | The colors used for constrained and unconstrained construction geometry. introduced in 1.0: The line type and line width can also be specified. |
| **Internal alignment geometry** | The colors used for constrained and unconstrained internal alignment geometry. introduced in 1.0: The line type and line width can also be specified. |
| **External construction geometry**introduced in 1.1 | The color used for external construction geometry. The line type and line width can also be specified. |
| **External defining geometry**introduced in 1.1 | The color used for external defining geometry. The line type and line width can also be specified. |
| **Fully constrained sketch** | The color used for a fully constrained sketch. |
| **Invalid sketch** | The color used for an invalid sketch. |
| **Information layer**introduced in 26.3 | The color used arc and line helpers, and also for the B-spline information layer. The line type and line width can also be specified. |
| **Grid and inactive helpers**introduced in 26.3 | The color used for the grid and inactive line helpers. |
| **Sketcher axes**introduced in 26.3 | The line type and line width used for the axes. |
| **Dimensional constraints** | The color used for driving dimensional constraints. introduced in 26.3: The line type and line width can also be specified. |
| **Constraint symbols** | The color used for driving geometric constraints. |
| **Reference constraints** | The color used for reference dimensional constraints. |
| **Expression dependent constraints** | The color used for expression dependent dimensional constraints. |
| **Deactivated constraints** | The color used for deactivated constraints. |
| **Colors Outside Sketcher: Vertex** | The color used for vertices (points) when not in edit mode. |
| **Colors Outside Sketcher: Edge** | The color used for edges when not in edit mode. |
| **Colors Outside Sketcher: Face** | The color used for internal faces formed by intersection geometry or closed loops when not in edit mode. |

The **Colors Outside Sketcher** colors can be overridden on a per-sketch basis by setting the View**Auto Color** property of the sketch to `false`.

## Related Preferences

Some aspects of Sketcher are controlled by settings located elsewhere in the Preferences Editor.

### Selection

The following settings are located on the Selection page of the General group.

**Selection radius:** Set in **Edit → Preferences → General → Selection → Radius**.

**Selection colors:** Set in **Edit → Preferences → General → Selection → Enable preselection** and **Enable selection**.

### Display

The following settings are located on the 3D View page of the Display group.

**Sketcher Vertex size**: Set in **Edit → Preferences → Display → 3D View → Marker size**

Switch Virtual Space Sketcher Sketcher

- **General:** New Sketch, Edit Sketch, Attach Sketch, Reorient Sketch, Validate Sketch, Merge Sketches, Mirror Sketch, Leave Sketch, Align View to Sketch, Toggle Section View, Cancel Editing, Stop Operation, Grid, Snap, Rendering Order

---

- **Geometries:** Point, Polyline, Line, Arc From Center, Arc From 3 Points, Elliptical Arc, Hyperbolic Arc, Parabolic Arc, Circle From Center, Circle From 3 Points, Ellipse From Center, Ellipse From 3 Points, Rectangle, Centered Rectangle, Rounded Rectangle, Triangle, Square, Pentagon, Hexagon, Heptagon, Octagon, Polygon, Slot, Arc Slot, B-Spline, Periodic B-Spline, B-Spline From Knots, Periodic B-Spline From Knots, Text, Toggle Construction Geometry

---

- **Constraints:**

  - **Dimensional Constraints:** Dimension, Horizontal Dimension, Vertical Dimension, Distance Dimension, Radius/Diameter Dimension, Radius Dimension, Diameter Dimension, Angle Dimension, Lock Position
  - **Geometric Constraints:** Coincident Constraint (Unified), Coincident Constraint, Point-On-Object Constraint, Horizontal/Vertical Constraint, Horizontal Constraint, Vertical Constraint, Parallel Constraint, Perpendicular Constraint, Tangent/Collinear Constraint, Equal Constraint, Symmetric Constraint, Block Constraint, Group Constraint, Refraction Constraint
  - **Constraint Tools:** Toggle Driving/Reference Constraints, Toggle Constraints

---

- **Sketcher Tools:** Fillet, Chamfer, Trim Edge, Split Edge, Extend Edge, External Projection, External Intersection, Carbon Copy, Select Origin, Select Horizontal Axis, Select Vertical Axis, Move/Array Transform, Rotate/Polar Transform, Scale, Offset, Mirror, Remove Axes Alignment, Delete All Geometry, Delete All Constraints, Copy Elements, Cut Elements, Paste Elements

---

- **B-Spline Tools:** Geometry to B-Spline, Increase B-Spline Degree, Decrease B-Spline Degree, Increase Knot Multiplicity, Decrease Knot Multiplicity, Insert Knot, Join Curves

---

- **Visual Helpers:** Select Under-Constrained Elements, Select Associated Constraints, Select Associated Geometry, Select Redundant Constraints, Select Conflicting Constraints, Toggle Circular Helper for Arcs, Toggle B-Spline Degree, Toggle B-Spline Control Polygon, Toggle B-Spline Curvature Comb, Toggle B-Spline Knot Multiplicity, Toggle B-Spline Control Point Weight, Toggle Internal Geometry, Switch Virtual Space

---

- **Additional:** Sketcher Dialog, Preferences, Sketcher scripting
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
