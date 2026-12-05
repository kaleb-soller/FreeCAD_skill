# Image CreateImagePlane
<!-- source: https://wiki.freecad.org/Image_CreateImagePlane | version: 26.3 | category: User_Documentation -->

Open Scaling Image

| Image CreateImagePlane |
| Menu location |
|---|
| *None* |
| Workbenches |
|---|
| Image |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| Image Open, Image Scaling |
|  |

## Description

The CreateImagePlane tool imports a bitmap image and places it on one of the XY, YZ or XZ planes.

## Usage

1. Press the Image CreateImagePlane button.
2. Select the desired image in your system.
3. Choose the plane where the image will be placed, give an offset value, and press OK.

The resulting ImagePlane object uses the ratio of 1 pixel to 1 millimeter; in order for the image to display well, it should have enough resolution.

When importing the image, you may wish to add an offset of `-0.1 mm` in order to place the image slightly behind the working plane; this will make it easy to trace (draw on top) the image with the Draft or Sketcher tools.

If no offset is given to the image initially, its position can still be adjusted in the property editor.

## Properties

Base

- Data**Position**: specifies the coordinates of the base point of the image plane.
- Data**Angle**: specifies the angle of rotation of the image plane.
- Data**Axis**: specifies the axis used for the rotation angle.

Image Plane

- Data**Image File**: specifies the image to use for this plane.
- Data**XSize**: specifies the width of the image plane.
- Data**YSize**: specifies the height of the image plane.

Open Scaling Image Image

- **Tools:** Open, Image plane, Scaling

---

- **Additional:** Bitmap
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
