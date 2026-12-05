# Basic TechDraw Tutorial
<!-- source: https://wiki.freecad.org/Basic_TechDraw_Tutorial | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Modeling |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| Less than an hour |
| Authors |
|---|
| WandererFan |
| FreeCAD version |
|---|
| 0.17 or higher |
| Example files |
|---|
| Basic Part Design for v0.17 Sample Basic TechDraw Tutorial Sample |
| See also |
|---|
| *None* |
|  |

## Introduction

This tutorial introduces the new user to some of the tools and techniques used in the Technical Drawing (TechDraw) Workbench. This tutorial is not a complete and comprehensive guide to the TechDraw Workbench and many of the tools and capabilities are not covered. This tutorial will take user through the steps needed to produce technical drawings of the part from the Basic Part Design Tutorial.

## Before You Begin

Download the sample file from the Part Design tutorial.

## The Task

In this tutorial, you will be using the TechDraw Workbench to create a 2D drawings of the 3D part below. We will create multiple Views of the part and add key dimensions. This Tutorial will not use every feature and tool available within the TechDraw Workbench, but should use enough to give the user of this tutorial a basic foundation upon which to build their knowledge and skills.

## The Part

## Creating a Drawing

### Startup

- You may wish to adjust your preference settings before beginning. See Note 1.
- First open the file containing our 3D part. Then make sure you are in the TechDraw Workbench.
- You will be selecting items in the Drawing window and/or the Combo panel. Selection in TechDraw works the same as in the 3D window. Items turn yellow when the cursor is in position to select them and turn green when selected. To select multiple items use the Ctrl key while clicking.

### Views and Dimensions

All work in TechDraw begins with a Page. Pages are based on Templates and contain Views.

1. Click on TechDraw PageDefault to create a new Page.
2. Click on Body in the 3D view or in the Combo view.
3. Click on TechDraw View. This will add the View to the page we just created.

Now we have a View on the Page looking down at the top of the Body. It is a little small, though.

1. Select Page in the Combo view and scroll to the Scale property on the Data tab.
2. Change the Scale from 1 to 2 and press Enter. The View will get bigger.
3. Drag the View away from the documentation block in the bottom right of the page.

Better, but a little boring. Let's add some Dimensions.

1. Select the top-left Vertex (small dot) with the LMB (Left Mouse Button), then also select (Ctrl+LMB) the bottom-left vertex.
2. Click on TechDraw VerticalDimension. Drag the dimension text away from the Body.
3. Try that again with the top-left and top-right Vertices and TechDraw HorizontalDimension.

### Editable Text

We should add some documentation to our drawing.

1. Click on the small green square beside Title in the documentation block. You'll get a pop-up window where you can change Title to something more meaningful.
2. Just for practice, put your name in the Designed by Name field the same way.

Getting better. Let's add some text to the page.

1. Click on TechDraw Annotation. A text block will appear in the middle of the page.
2. Drag the text block away from the main View.
3. Click on Annotation in the Combo view and scroll to the Text property on the Data tab.
4. Click in the data area, then click on the ellipsis at the right of the field. You'll get a pop-up window where you can change the text to something more meaningful.

Before we leave this Page, let's see what it will look like when we print it.

1. Click on TechDraw ToggleFrame. The Vertices and View frames will disappear. You can get them back by clicking Toggle again.

### Multiple Views of a Single Part

Let's create a multiview drawing using a different Template as a starting point. We'll be using the First Angle convention, but you can change to Third Angle if that is your local convention.

1. Click on TechDraw PageTemplate. A file chooser dialog will appear. Select a template file. We're going to use "ANSIB.SVG". A new tab will appear.
2. Select "Body" and "Page001" (if you have more than one page in your document, you need to tell TechDraw which one to use).
3. Click on TechDraw ProjectionGroup. The familiar small view in the middle of the page will appear and a dialog will appear in the Task panel.
4. Click on several boxes in the Secondary Views section of the dialog.
5. Drag the View labelled "Front". All the other Views move with it.
6. Change the Scale drop down box from Page to Custom and change the Custom Scale to 2:1. Press the OK button.

1. In the View labelled "TopLeftFront", select the two Vertices at the extreme ends of the front edge of the work piece.
2. Click on TechDraw LengthDimension. Drag the dimension text away from the Body.

### Linking Dimensions to 3D Model

Do you notice a problem with the dimension we just created?

From the first part of this tutorial, we know that the work piece is 53 mm wide, but our new dimensions reads 43.27. This is because "TopLeftFront" is an isometric projection, and our first drawing was an orthogonal (multiview) projection. To get the right value, we need to link our dimension directly to the 3D model.

1. Note the name of our faulty dimension in the Combo panel. We'll need it in a minute.
2. Change to the 3D tab and select the Vertices at the ends of the front edge of the work piece. Also select Page001.
3. Click on TechDraw LinkDimension. A dialog will open in the Task panel.
4. In the dialog, move our dimension from the Available column to the Selected column. Press OK.
5. Return to Page001. Our dimension should now read the correct value of 53. (if you still see 43.27, you may need to press the Recompute button or drag the dimension value a bit until it changes.)

## Going Further

In this tutorial you have learned enough about TechDraw to produce a drawing like this one (by NormandC). See Note 2.

 There is much more functionality in TechDraw for you to explore - Section Views, Detail Views, Svg Symbols, Images, face hatching.

## Notes

1. There is an excellent set of suggested preferences in this Forum post.
2. This drawing was produced in v0.18. It shows dimensions in the proper format for an isometric view. In v0.17 the extension lines will be perpendicular to the edge rather than aligned with the axes.

## Additional Resources

- FreeCAD file of this exercise for comparison (made with 0.17) Download

TechDraw

- **Page:** New Page, New Page From Template, Update Template Fields, Redraw Page, Print All Pages, Export Page as SVG, Export Page as DXF

---

- **TechDraw Views:** New View, Broken View, Section View, Complex Section View, Detail View, Projection Group, Clip Group, Insert SVG, Bitmap Image, Share View, Project Shape

---

- **Views From Other Workbenches:** Active View, Draft View, BIM View, Spreadsheet View

---

- **Dimensions:** Dimension, Length Dimension, Horizontal Length Dimension, Vertical Length Dimension, Radius Dimension, Diameter Dimension, Angle Dimension, Angle Dimension From 3 Points, Area Annotation, Horizontal Extent Dimension, Vertical Extent Dimension, Repair Dimension References

---

- **Hatching:** Image Hatch, Geometric Hatch

---

- **Symbols:** Weld Symbol, Surface Finish Symbol, Hole/Shaft Fit

---

- **Stacking:** Stack Top, Stack Bottom, Stack Up, Stack Down

- **Aligning:** Align Vertices/Edge Vertically, Align Vertices/Edge Horizontally

---

- **Attributes/Modifications:** Select Line Attributes, Cascade Spacing and Delta Distance, Change Line Attributes, Extend Line, Shorten Line, Toggle View Lock, Position Section View, Align Horizontal Chain Dimensions, Align Vertical Chain Dimensions, Align Oblique Chain Dimensions, Cascade Horizontal Dimensions, Cascade Vertical Dimensions, Cascade Oblique Dimensions, Area Annotation, Arc Length Annotation, Customize Format Label

- **Centerlines/Threading:** Circle Centerlines, Bolt Circle Centerlines, Cosmetic Thread Hole Side View, Cosmetic Thread Hole Bottom View, Cosmetic Thread Bolt Side View, Cosmetic Thread Bolt Bottom View, Cosmetic Intersection Vertices, Offset Vertex, Cosmetic 1 Point Circle, Cosmetic 2 Point Circle, Cosmetic 3 Point Circle, Cosmetic Arc, Cosmetic Parallel Line, Cosmetic Perpendicular Line

- **Format/Organize Dimensions** Horizontal Chain Dimension, Vertical Chain Dimension, Oblique Chain Dimension, Horizontal Coordinate Dimension, Vertical Coordinate Dimension, Oblique Coordinate Dimension, Horizontal Chamfer Dimension, Vertical Chamfer Dimension, Arc Length Dimension, Insert '⌀' Prefix, Insert '□' Prefix, Insert 'n×' Prefix, Remove Prefix, Increase Decimal Places, Decrease Decimal Places

---

- **Annotations:** Text Annotation, Rich Text Annotation, Balloon Annotation, Axonometric Length Dimension

- **Add Lines:** Leader Line, Centerline on Face, Centerline Between 2 Lines, Centerline Between 2 Points, Cosmetic Line Through 2 points, Edit Line Appearance, Toggle Edge Visibility

- **Add Vertices:** Cosmetic Vertex, Midpoint Vertices, Quadrant Vertices

---

- **Miscellaneous:** Remove Cosmetic Object

---

- **Additional:** Line Groups, Templates, Hatching, Geometric dimensioning and tolerancing, Preferences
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
