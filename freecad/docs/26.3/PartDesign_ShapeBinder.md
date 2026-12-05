# PartDesign ShapeBinder
<!-- source: https://wiki.freecad.org/PartDesign_ShapeBinder | version: 26.3 | category: User_Documentation -->

Scale Involute Gear PartDesign

| PartDesign ShapeBinder |
| Menu location |
|---|
| Part Design → Shape Binder |
| Workbenches |
|---|
| PartDesign |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.17 |
| See also |
|---|
| PartDesign SubShapeBinder, PartDesign Clone |
|  |

## Description

The PartDesign ShapeBinder tool creates a shape binder referencing geometry from a single parent object. A ShapeBinder is used inside a PartDesign Body to reference geometry outside the Body. Using external geometry directly in a Body is not allowed and will lead to out of scope errors.

A ShapeBinder will track the relative placement of the referenced geometry, which is useful in the context of creating assemblies, if its Data**Trace Support** property is set to `true`. See the Example below to understand how this works.

The referenced geometry can either be a single object (for example a Part Box, a PartDesign Body, or a sketch or Feature inside a Body), or one or more subelements (faces, edges or vertices) belonging to the same parent object. Which geometry should be selected depends on the intended purpose of the ShapeBinder. For a Boolean operation you would need to select a solid. For a Pad operation a face or a sketch can be used. And for the external geometry in a sketch, or to attach a sketch, any combination of subelements may be appropriate. The referenced geometry can also belong to the Body the ShapeBinder is nested in.

From two selected faces a ShapeBinder is created in a still empty Body. Geometry from the ShapeBinder can then be used as external geometry in a sketch in that Body.

## Usage

1. Activate the Body the ShapeBinder should be nested in.
2. Optionally select a single object, or one or more subelements belonging to the same parent object. Subelements can only be selected in the 3D View.
3. Select the **Part Design →  Shape Binder** option from the menu.
4. The **Shape Binder Parameters** task panel opens.
5. Optionally select an object, this is not required if you want the select subelements:

  1. Press the Object button.
  2. Select an object in the Tree View or the 3D View.
  3. Any previously selected subelements will be removed.
  4. If a Body is selected here, selecting its subelements will only be possible if its View**Display Mode Body** property is set to `Tip`.

6. Optionally select subelements:

  1. Press the Add Geometry button.
  2. Select a subelement in the 3D View.
  3. The Add Geometry button has to be pressed for every subelement you want to add.
  4. Only subelements belonging to the same parent object can be selected. If required use the Object button to select a different parent object.

7. Optionally remove subelements:

  1. Press the Remove Geometry button.
  2. Select a subelement in the 3D View.
  3. The Remove Geometry button has to be pressed for every subelement you want to remove.

8. Press the OK button.

## Options

To edit a ShapeBinder double-click it in the Tree View, or right-click it and select **Edit Shape Binder** from the Tree View context menu.

## Notes

- A ShapeBinder can be dragged out of the Body it is nested in, and dropped onto the  document node in the Tree View. Such an unnested ShapeBinder can be used as the Base Feature for a new Body.
- A ShapeBinder created from a sketch can have an opposite "tool direction". For example a Pad created from the sketch may extend in the +Y direction, while a Pad, with the same properties, created from the ShapeBinder extends in the -Y direction. Toggling the Data**Reversed** property (or checkbox) will solve this.

## PartDesign SubShapeBinder vs. PartDesign ShapeBinder

The PartDesign SubShapeBinder tool and the PartDesign ShapeBinder tool are quite similar. Their names are somewhat confusing as both can reference whole objects and subelements.

The main differences are:

- Editing a PartDesign ShapeBinder is easier. Double-clicking the object in the Tree View will open a task panel.
- A PartDesign ShapeBinder can either reference a single whole object, or subelements belong to a single parent object. A PartDesign SubShapeBinder does not have these restrictions.
- Only PartDesign SubShapeBinders can reference geometry from an external file.
- A PartDesign SubShapeBinder always tracks the relative placement of the referenced geometry. For a PartDesign ShapeBinder this behavior is optional through its Data**Trace Support** property.
- Only PartDesign SubShapeBinders support 2D offsetting.

While keeping in mind that each of these tools has its pros and cons and the choice may depend on the use case, one can conclude that using a SubShapeBinder is currently recommended for most applications due to its versatility and range of options. More about these tools can be found in MangoJelly's video FreeCAD For Beginners 34: Part Design Shape Binder vs Sub Shape Binder.

## Properties

- Data**Support** (`LinkSubListGlobal`): support for the geometry.
- Data**Trace Support** (`Bool`): Default is `false`. When `true`, the shape binder does observe relative placements of the parts and bodies (by manipulating values of its hidden Data**Placement** property).

## Example

The example uses the ShapeBinder Feature to make a hole (with or without threads) through more than one body. Normally the Hole function of the Part Design workbench is limited to a single body. The example uses two cubes facing each other but misaligned in an arbitrary way. The holes are created with sketches containing a circle for every hole (the diameter is ignored by the hole function). When you copy the sketch to the other cube it will be at the same position in the local cube coordinate system. In the image this is shown by the white circle on the back cube. This is not what we want, because the hole at that position would not be aligned to the hole in the front cube.

Example setup for showing how to make holes through different bodies. The white circle shows that copying sketches is not enough

Here is how you use the ShapeBinder Feature to achieve it:

1. Prepare a scene as per the above image. If you use the cubes from the Part workbench, remember that you must put them into a Body container. Each one in a single body container. Otherwise the PartDesign functions would not work. If you build them from sketches the system should create body containers by default.
2. In the Property View change the placement of the second cube so that it touches the first cube with a side displacement.
3. Select the PartDesign workbench
4. Create a sketch on the front face of the first cube and place a circle anywhere and close the sketch
5. Select the sketch in the tree and press the Hole button. Before make sure the first body is the active body (double-click).
6. Select a hole of appropriate size. The image above had also counterbore selected. Close the Hole function.
: Now the image should look as above. When you hide the first cube (select and press space) you can see that the hole does not reach the second cube. It will not, even when you select **Through All**, or when you enter a really large distance in the Hole task panel. The hole is always limited to a single body.
: Here is where our ShapeBinder comes in.
7. First select the back cube. This is the target where the ShapeBinder will be added. It must be activated before, so be sure it has been double-clicked.
8. In the tree select the sketch we used for the hole. It's important to not activate the first body.
9. Select the shapeBinder function.
: A task panel should open. In the line **Object** the name of our sketch should be visible. If you had selected the function without selecting the sketch, you could press Object and then select the sketch from the list. It's recommended to select it first in order to get the right one, especially if you have many sketches with automatically generated names such as Sketch001 and following. **Add Geometry** is not useful for us, because we want to select the whole sketch. **Add Geometry** is used if only parts should be selected.
10. Press OK to close the task panel and check that a new item has been added to the tree of the second cube.
: When you toggle the visibility of the ShapeBinder it is shown yellow in the 3D View. However it's on the wrong position, just as the white circle in the image above. That is because of the default setting for the Trace parameter.
11. In the Property View of the ShapeBinder in the Data tab set the **Trace Support** parameter to true. The default was false.
: With **Trace Support** true, the ShapeBinder is not affected by local transformations of the target body, e.g. our translations. The shape remains exactly where the original front object shape has been. Try moving the front object around and you can see that the ShapeBinder always follows to the new position.
12. Select the ShapeBinder in the tree and press the Hole button. If you enter the same values as for the initial hole you will notice that no hole is created in the second cube. This is because a ShapeBinder in some cases has an opposite "tool direction" compared to the referenced sketch. To solve this check the Reverse checkbox. Press OK to finish.
13. You now have linked holes in two different bodies. If you change the position of the circle in the sketch, both holes will adapt. You can even add new circles in the sketch to create additional linked holes.

Scale Involute Gear PartDesign PartDesign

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
