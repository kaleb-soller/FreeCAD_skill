# Points Convert
<!-- source: https://wiki.freecad.org/Points_Convert | version: 26.3 | category: User_Documentation -->

Export Structure Points

| Points Convert |
| Menu location |
|---|
| Points → Convert to Points |
| Workbenches |
|---|
| Points |
| Default shortcut |
|---|
| *None* |
| Introduced in version |
|---|
| - |
| See also |
|---|
| *None* |
|  |

## Description

The **Points Convert** command creates point clouds from shape objects or mesh objects.

Here a shape object refers any object with a Data**Shape** property. Objects created with the Part and PartDesign workbench are shape objects. But so are objects created with the Sketcher and Draft workbench.

## Usage

1. Select one or more objects.
2. There are several ways to invoke the command:

  - Press the Convert to Points button.
  - Select the **Points →  Convert to Points** option from the menu.

3. The **Distance** dialog box opens.
4. Enter the **maximum distance**. The value must be in the `0.01` - `10.00` range.
5. Press the OK button to close the dialog box and finish the command.

## Properties

Point cloud objects are App GeoFeature objects with the following additional properties. Select the **Show hidden** option from the Property View context menu to display the hidden properties.

### Data

Base

- Data (Hidden)**Points** (`PointsKernel`): a Points Kernel associated with this object.
- Data (Hidden)**Normal** (`NormalList`): a list of normals. This property is only available for point clouds created with the Points Convert command from mesh objects or shape objects with faces.

Structured points

- Data**Height** (`Integer`): the number of unique Y coordinates in the point cloud. This property is only available for point clouds created with the Points Structure command.
- Data**Width** (`Integer`): the number of unique X coordinates in the point cloud. This property is only available for point clouds created with the Points Structure command.

### View

Base

- View**Point Size** (`FloatConstraint`): the size in pixels of the points in the 3D View.

Export Structure Points Points

- **Tools:** Convert to Points, Structured Point Cloud, Import Points, Export Points, Cut Point Cloud, Merge Point Clouds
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
