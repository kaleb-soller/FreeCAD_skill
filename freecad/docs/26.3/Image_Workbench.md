# Image Workbench
<!-- source: https://wiki.freecad.org/Image_Workbench | version: 26.3 | category: User_Documentation -->

Index The **Image Workbench** is no longer included after version 0.20.
 Its functionality has been integrated in Std Base. See Std Import and Std ViewLoadImage. Image workbench icon

## Introduction

The Image Workbench manages different types of bitmap images, and allows you to open them in FreeCAD.

## Tools

- Open...: open an image on a new viewport.
- Create image plane...: import an image to a plane in the 3D view.
- Scale image plane: scale an image imported to a plane.

## Features

- Like a Sketch, an imported image can be attached to one of the main planes XY, XZ, or YZ, and given a positive or negative offset.
- The image is imported with relation of 1 pixel to 1 millimeter.
- The recommendation is to have the imported image at a reasonable resolution.

## Workflow

A major use of this workbench is tracing over the image, with the Draft or Sketcher tools, in order to generate a solid body based on the contours of the image.

Tracing over an image works best if the image has a small negative offset, for example, -0.1 mm, from the working plane. This means that the image will be slightly behind the plane where you draw your 2D geometry, so you won't draw on the image itself.

The offset of the image can be set during import, or changed later through its properties.

Index Image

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
