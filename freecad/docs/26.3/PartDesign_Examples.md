# PartDesign Examples
<!-- source: https://wiki.freecad.org/PartDesign_Examples | version: 26.3 | category: User_Documentation -->

This documentation is not finished. Please help and contribute documentation.

GuiCommand model explains how commands should be documented. Browse Category:UnfinishedDocu to see more incomplete pages like this one. See Category:Command Reference for all commands.

See WikiPages to learn about editing the wiki pages, and go to Help FreeCAD to learn about other ways in which you can contribute.

## Introduction

Sometimes you need a hint how powerful a tool is, without too much explanation.

This is a collection of examples that can be achieved with certain tools. For detailed explanations see the tool descriptions and search the web for tutorials.

## Pad

PartDesign Pad is a tool to create Pad objects, which are prismatic objects such as extrusion objects, cylinders, cones, cubes, wedges...

Each object is based on an outline (yellow), that defines the cross-section shape (preferably made with the Sketcher Workbench).

The outline is dragged along a direction (extruded) to provide the object with a thickness or a length.
 By default it is the normal direction of the plane containing the outline (sketch plane). Optionally the direction can be altered by editing parameters in the properties panel or by selecting a separate straight line (white).

**Gallery**

### Prismatic Primitives

| **Cylinder** |  | - Outline: **circle**. |
| **Cube** |  | - Outline: **square**. - Extrusion length: equals length of square edges. |
| **Cuboid** |  | - Outline: **rectangle**. |
| **Regular Prism** |  | - Outline: **hexagon**. |
| **Wedge** |  | - Outline: **triangle**. |

### Prismatic Profiles

| **L-profile** |  | - Outline: **L** shape. : |
| **C-profile** |  | - Outline: **C** shape. |
| **Z-profile** |  | - Outline: **Z** shape. |
| **T-profile** |  | - Outline: **T** shape. |
| **Double-T-profile** |  | - Outline: **H** shape, with flange width < flange offset. |
| **H-profile** |  | - Outline: **H** shape, with width = height. |

## Additive Pipe

PartDesign Additive pipe is a tool to create AdditivePipe objects such as sweep objects, extrusion objects, rotation objects, cylinders, cones, cubes, pyramids, spheres...

Each object is based on at least two lines (preferably made with the Sketcher Workbench):

- One outline (yellow), to define the cross-section shape.
- One spine (white), to sweep along. (See Tracing profiles for information about spines)

It is not hard to realize that some objects can be created with other tools too, but would you have guessed how versatile this tool is without these examples?

**Gallery**

### Circular Sweep Objects

| **Sphere** |  | - Outline: a**180° arc** and a **line** connecting the end points. - Spine: full **circle**. |
| **Sphere Segment** |  | - Outline: a **180° arc** and a **line** connecting the end points. - Spine: a **240° arc**. : This function can create segments of any angle except 180° exactly, because it has a problem with start and end plane being coplanar. |
| **Hemisphere** |  | - Outline: a **90° arc** and two perpendicular **lines** connecting the end points. - Spine: a full **circle**. |
| **Torus** |  | - Outline: full **circle**. - Spine: full **circle**. |
| **Cone** |  | - Outline: **triangle** with one edge lying on the centreline. - Spine: full **circle**. |
| **Cylinder** |  | - Outline: **rectangle** with one edge lying on the centreline. - Spine: full **circle**. |
| **Pipe** Hollow Cylinder |  | - Outline: **rectangle**. - Spine: full **circle**. |

### Prismatic Objects

Straight Sweep Objects

| **Cylinder** |  | - Outline: **circle**. - Spine: straight **line**. |
| **Cube** |  | - Outline: **square**. - Spine: straight **line**, same length as square edges. |
| **Cuboid** |  | - Outline: **rectangle**. - Spine: straight **line**. |
| **Wedge** |  | - Outline: **triangle**. - Spine: straight **line**. |
| Regular **Prism** |  | - Outline: regular **hexagon**. - Spine: straight **line**. |
| Star-shaped Prism |  | - Outline: regular **star-shape**. - Spine: straight **line**. |
| Double-T Beam |  | - Outline: **beam section**. - Spine: straight **line**. |

### Conical Objects

| **Cone** |  | - Outlines: Base: full **circle**, Top: **point**. - Spine: straight **line**. : (Tip point is an end point of an auxiliary line) |
| **Pyramid** |  | - Outlines: Base: **square**, Top: **point**. - Spine: straight **line**. : (Tip point is an end point of an auxiliary line) |
| Tilted Pyramid |  | - Outlines: Base: **square**, Top: **point**. - Spine: straight **line**. : (Tip point is the end point of the path) |

### Curved Sweep Objects

| **Hose** (Pipe) |  | - Outline: 2 concentric **circles**. - Spine: curved **line**. |
| Square **Pipe** |  | - Outline: 2 concentric **squares**. - Spine: curved **line**. |
| **Wire** |  | - Outline: **circle**. - Spine: curved **line**. |
| Horn |  | - Outlines: Base: **circle**, Top: (smaller) **circle**. - Spine: curved **line**. |
| Legendary **Hex-Wrench** |  | - Outline: **hexagon**. - Spine: curved **line**. |

### Spiral and Helical Objects

| Coil Spring |  | - Outline: **circle**. - Spine: Part Helix. |
| Hairspring Balance Spring |  | - Outline: **rectangle**. - Spine: Part Spiral. |
| **Volute Spring**, Conical Spring |  | - Outline: **rectangle**. - Spine: Part Helix with an angle. |

### Transition Objects

| Square to Circle via path |  | - Outlines: Base: **square**, Top: **circle**. - Spine: curved **line**. |
| Square to Circle direct |  | - Outlines: Base: **square**, Top: **circle**. - Spine: straight **line**. |
| Polygon to Star |  | - Outlines: Base: **pentagon**, Top: **star shape**. - Spine: straight **line**. |

### Options

#### Corner Transition

A polyline can be used as a spine, and the property **Transition** influences the shapes of the corners.

Transformed needs special attention as it can produce flat areas where the thickness is 0.

| Parameter | Iso View | Top View |
|---|---|---|
| **Transformed** | : Inner and outer corners are edges. | : The basic shape does not follow the line orientation. |
| **Right corner** | : Inner and outer corners are edges. | : The basic shape follows the line orientation. |
| **Round corner** | : The corners lying outside the spine are rounded. | : The basic shape follows the line orientation. |

#### Orientation Mode

| Parameter | Iso View | Top View |
|---|---|---|
| **Standard** | : Location and orientation follow the spine. : | : (If the object is twisted in an unexpected way, try Frenet) |
| **Fixed** | : Location follows the spine and orientation stays the same as basic shape. | : This tends to cause self intersections which lead to further errors: a ghost face in this case. |
| **Frenet** | : Location and orientation follow the spine, based on a different algorithm than Standard. | : The basic shape follows the line orientation. |
| **Auxiliary** | : Location follows the spine with a twist around the spine that is controlled by an auxiliary curve (blue). | : (It is hard to recognise but there is an angle between the planes of auxiliary curve and spine that is responsible for the twist) |
| **Binormal** |  |  |
