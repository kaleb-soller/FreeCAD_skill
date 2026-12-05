# Rocket NoseCone
<!-- source: https://wiki.freecad.org/Rocket_NoseCone | version: 26.3 | category: User_Documentation -->

Transition Rocket Workbench

| Rocket NoseCone |
| Menu location |
|---|
| Rocket → Nose Cone |
| Workbenches |
|---|
| Rocket Workbench |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| 0.19 |
| See also |
|---|
| *None* |
|  |

## Description

Nose cones come in a variety of shapes and sizes, most of which are difficult to model without programming. For many rocket builders, this makes the process unworkable. This command allows for nose cone creation using simple properties combined with a specialized task dialog.

## Usage

1. There are several ways to invoke the command:

  - Press the Nose Cone button.
  - Select the **Rocket →  Nose Cone** option from the menu.
  - Double click on a Nose Cone object in the Tree view.

2. Set options and press OK.

## Options

### Nose Cone Types

The theory behind the various nose cone shapes is explained here: Nose cone design

Supported nose cone types include:

- Cone.

Conical

- Blunted Cone. For all blunted shapes, the tip is spherically rounded with a specified diameter. The length is the actual length of the nose and not the virtual length described in the Nose cone design reference.

Spherically Blunted Cone

- Ogive.

Ogive

- Blunted Ogive. For all blunted shapes, the tip is spherically rounded with a specified diameter. The length is the actual length of the nose and not the virtual length described in the Nose cone design reference.

Spherically Blunted Ogive

- Secant Ogive.

Secant Ogive

- Elliptical.

Elliptical

- Spherical. This is a special case of the elliptical nose cone where the length is 1/2 of the diameter.

Spherical

- Parabola. The shape commonly thought of as a parabola is not generated using a parabolic series, but a power series with a coefficient of 1/2. This is explained in the Wikipedia article.

Parabola (Power series with coefficient 1/2)

- Parabolic series. This shape is constrained using a coefficient, as explained in the Wikipedia article.

Parabolic series with coefficient 1/2

Parabolic series with coefficient 1

- Von Karman. A Haack series with a coefficient of 0

Von Karman (Haack series with coefficient 0)

- Haack Series. This shape is constrained using a coefficient, as explained in the Wikipedia article.

Haack series with coefficient 1/3

Haack series with coefficient 2

### Nose Cone Styles

Nose cones can be drawn in one of 3 styles:

- Solid: The cone is constructed as a solid piece, such as out of balsa wood.

- Hollow: The cone is hollow on the inside having a specified thickness. The end is not sealed.

- Capped: Similar to hollow, except the end is sealed.

### Shoulders

Nose cones can be created with or without shoulders:

Ogive with shoulder

Ogive without shoulder

## Properties

Nose Cone

- Data**Blunted Diameter**: The diameter of the spherical portion at the tip of the nose
- Data**Coefficient**: Combined with the Nose Type, this defines the shape of the nose cone, see Options
- Data**Diameter**: The diameter of the base of the nose cone
- Data**Length**: The length of the nose cone without the shoulder. For all blunted shapes, the length is the actual length of the nose and not the virtual length described in the Nose cone design reference.
- Data**Nose Style**: Defines the style of the nose cone, see Options
- Data**Nose Type**: Defines the shape of the nose cone using the coefficient when required, see Options
- Data**Ogive Diameter**: The diameter of the Ogive circle. This is only required for the Secant Ogive nose cone type
- Data**Resolution**: Used internally, this parameter defines the number of data points to use when drawing the outline of the nose cone
- Data**Shoulder**: True when the Nose Cone includes a shoulder
- Data**Shoulder Diameter**: The diameter of the shoulder. This must be less than the radius of the Nose Cone
- Data**Shoulder Length**: The length of the shoulder
- Data**Shoulder Thickness**: When the Nose Style is hollow or capped, this will determine the wall thickness of the shoulder
- Data**Thickness**: When the Nose Style is hollow or capped, this will determine the wall thickness of the nose cone

Rocket Component

These parameters are provided for information and have no effect on the design of the component.

- Data**Description**: Description of the component
- Data**Manufacturer**: Manufacturer when known
- Data**Material**: Material when known
- Data**Part Number**: Manufacturer part number

## Tutorials and Learning

Rocket Workbench Nose Cones Tutorial on YouTube

Transition Rocket Workbench User documentation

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
