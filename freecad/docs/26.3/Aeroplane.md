# Aeroplane
<!-- source: https://wiki.freecad.org/Aeroplane | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Part Workbench |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 10 minutes |
| Authors |
|---|
| Hughthecat |
| FreeCAD version |
|---|
|  |
| Example files |
|---|
|  |
| See also |
|---|
| *None* |
|  |

## First Steps

We will be working in the Part Workbench - select it from menus via **View → Workbench → Part** or from the Workbench Selector.

- Create a new empty document.
- Switch to isometric view.
- Toggle the axis cross.
- Ensure you have the Combo View showing.

- Create a cylinder by clicking on the Cylinder button.
- Select it by clicking on Cylinder in the Project viewer.
- Click on the Data tab at the bottom of the Project viewer or double click the Cylinder object and open the Geometric Primitives settings in the Tasks tab.

Change the Height to 20mm. Leave the Radius at 2mm. Press Enter or click OK to accept changes.

Click on Placement (note the little +) and a button with three dots will appear .... Click on it. (You can also select: **Edit → Placement**). The Placement task panel appears.

If you are unfamiliar with the XYZ axes then have a play with the numbers in the Translation box. When finished playing click on the Reset button.

## Second Steps

We are now going to rotate the cylinder so that it is lying along the X axis. To do this it needs to be rotated around the Y axis. The Rotation box should say 'Rotation axis and angle' so change the Axis to Y and increment the Angle until it reaches 90. Click on OK.

I like to play with rotating the view at this point (and often!) so by all means do so. You should find the 'seam' of the cylinder on the underside.

We are now going to add and modify a cube so click on the Cube button. Select it by clicking on Cube in the Project viewer. Change the Length to 5mm, the Width to 20mm and the Height to 1mm.

Click on Placement → ... to get the Tasks viewer. Using the Translation box enter Y: -10 and Z: -1. Click on OK

We are now going to merge these two shapes together with a Boolean Operation. Click on the Boolean button and the Tasks viewer will display the Boolean Operation selector.

Make sure Union is selected, and that the Cylinder and the Cube are each ticked once in the two shape lists. Click on Apply. Click on Close. You now have a single object called **Fusion**.

Let's add one more cube to finish off our model. Create a Cube, Select it and change its Length to 3mm, Width to 1mm and Height to 5mm. Change its Placement by Y: -0.5.

We now need to join our Fusion to Cube001 so we'll do it the quick way. Click on Fusion in the Project viewer and Ctrl+click on Cube001. This selects both parts together. Now click on the Fuse button to get **Fusion001**.

You should now have a simple aeroplane model. Right-click on **Fusion001** and Rename it **Aeroplane**.

I think the wings need to be moved forward a bit but if I select Aeroplane and try changing its Placement X Translation the whole thing moves. I only want to move the wings so cancel the Placement.

Expand Aeroplane (click on the [+] beside it) and expand Fusion.

Click on Cube and open its Placement. Notice it already has Y: -10 and Z: -1 in the Translation. Change the X translation to 3 and click on Apply. That's better. Click OK.

## Rotations

Click on Aeroplane and get its Placement into Tasks. In the Rotation section change where it says 'Rotation axis with angle' to 'Euler angles' because they're a lot easier to work with.

**Yaw** is the rotation about the **Z axis**, that is to say a rotation from left to right. (The yaw angle is the **Psi ψ**).

**Pitch** is rotation about the **Y axis**, that is to say nose-up and nose-down. (The Pitch angle is the **Phi φ**).

**Roll** is rotation about the **X axis**, that is to say wing up and down. (The Roll angle is the **Thêta θ**).

However, even here there are some important things to remember:

- Positive Rotations are clockwise when viewed from the Origin outwards along a positive axis. Or to put it another way: Positive Rotations are anticlockwise when viewed from a positive axis towards the Origin.

- Although the three labels are Yaw, Pitch and Roll that's not really what they are. Yaw, Pitch and Roll are references to the *body coordinates* of an object in 3D space. The labels should be Heading, Elevation and Bank or even Azimuth, Inclination and Bank because they actually refer to the *space coordinates* of the 3D system. These are the **Tait-Bryan angles**. If you want more information then try Euler Angles.

- With the Aeroplane in its present position simple rules apply. Yaw is rotation around the Z axis, ie left and right. Pitch is rotation around the Y axis, ie nose up and down. Roll is rotation around the X axis, ie wings up and down. That's fine to start with but it's not going to be true later!

Have a play with the three YPR numbers. You only need to change things by a few degrees to get the idea. Reset when you finished.

Now we're going to see why the Yaw-Pitch-Roll labels are not really suitable. Change the Roll number to 90°. Yaw should move the nose of the aeroplane up and down and Pitch should move it side to side *as viewed from outside the aeroplane* which is where we are. Do they? No they don't! Pitch changes the yaw and Yaw changes the pitch. OK, Reset.

So, a better way of thinking about rotations is that Yaw changes your Longitude, Pitch changes your Latitude and Roll changes the direction (North, South, East, or West) that you're facing. Or you could check out Axes conventions for other descriptions.

Right, back to work. Change Yaw to 45° and Pitch to -30°. Click on OK to show that the operation has been completed. Now get back the Placement Task and look at the Rotation box. It has reverted to 'Rotation axis with angle' and has some wierd numbers Axis and Angle boxes. Mine had Axis: (0.219493,-0.529904,0.819161) and Angle: 53.65°. The three numbers in brackets are the XYZ components of a unit vector in the 3D space. It is the axis about which our original Aeroplane was rotated to get our final Aeroplane. The angle is how much it was rotated. Clever, huh, but not very friendly! It was Euler who showed that you could combine a series of XYZ rotations into one rotation about one axis.

Here's some more suggestions for playing with the Aeroplane:

- Change the Z Location (and Apply) then change the YPR numbers and see what the effect is. Then try changing the X and Y Locations and rotating.
- Change the X Centre (and Apply) then change the YPR numbers and see what the effect is. Then try changing the Y and Z Centres and rotating.

I hope this little tutorial has helped you to get a feel for rotations.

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
