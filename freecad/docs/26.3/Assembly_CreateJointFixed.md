# Assembly CreateJointFixed
<!-- source: https://wiki.freecad.org/Assembly_CreateJointFixed | version: 26.3 | category: User_Documentation -->

CreateJointRigidGroup CreateJointRevolute Assembly

| Assembly CreateJointFixed |
| Menu location |
|---|
| Assembly → Fixed Joint |
| Workbenches |
|---|
| Assembly |
| Default shortcut |
|---|
| F |
| Introduced in version |
|---|
| 1.0 |
| See also |
|---|
| *None* |
|  |

## Description

The Assembly CreateJointFixed tool creates a joint locking two assembly parts together, preventing any relative movement or rotation.

## Usage

1. Optionally select two geometric entities of two different parts. Other selections will be rejected.
2. There are several ways to invoke the tool:

  - Press the Fixed Joint button.
  - Select the **Assembly →  Fixed Joint** option from the menu.
  - Use the keyboard shortcut: F.

3. If valid entities were pre-selected, the parts are moved so that the selected references meet.
4. The **Joint** dialog opens in the task panel listing the selected entities.
5. Optionally change the joint type in the dropdown list:

  - Select **Fixed**.

    1. If the selection list is empty: select two geometric entities.
    2. The parts are moved to meet at their selected entities.
    3. Optionally enter an *Offset* value.
    4. Optionally enter a *Rotation* value.
    5. Optionally press  to change the direction of the joint.

  - Select **Revolute**.

    1. If the selection list is empty: select two geometric entities.
    2. The parts are moved to meet at their selected entities.
    3. Optionally enter an *Offset* value.
    4. Optionally press  to change the direction of the joint.
    5. Optionally check the **Min angle** option and enter a value.
    6. Optionally check the **Max angle** option and enter a value.

  - Select **Cylindrical**.

    1. If the selection list is empty: select two geometric entities.
    2. Optionally press  to change the direction of the joint.
    3. Optionally check the **Min length** option and enter a value.
    4. Optionally check the **Max length** option and enter a value.
    5. Optionally check the **Min angle** option and enter a value.
    6. Optionally check the **Max angle** option and enter a value.

  - Select **Slider**.

    1. If the selection list is empty: select two geometric entities.
    2. Optionally enter a *Rotation* value.
    3. Optionally press  to change the direction of the joint.
    4. Optionally check the **Min length** option and enter a value.
    5. Optionally check the **Max length** option and enter a value.

  - Select **Ball**.

    1. If the selection list is empty: select two geometric entities.

  - Select **Distance**.

    1. If the selection list is empty: select two geometric entities.
    2. Optionally enter a *Distance* value.
    3. Optionally press  to change the direction of the joint.

  - Select **Parallel**.

    1. If the selection list is empty: select two geometric entities.
    2. Optionally press  to change the direction of the joint.

  - Select **Perpendicular**.

    1. If the selection list is empty: select two geometric entities.

  - Select **Angle**.

    1. If the selection list is empty: select two geometric entities.
    2. Optionally enter an *Angle* value.

  - Select **RackPinion**.

    1. If the selection list is empty: select two geometric entities of two different parts that have previously been used to define a Slider joint and a Revolute joint. The slider direction and rotation axis must be perpendicular.
    2. Optionally enter a *Pitch radius* value.

  - Select **Screw**.

    1. If the selection list is empty: select two geometric entities of two different parts that have previously been used to define a Slider joint and a Revolute joint. The slider direction and rotation axis must be parallel.
    2. Optionally enter a *Pitch radius* value.

  - Select **Gears**.

    1. If the selection list is empty: select two geometric entities of two different parts that have previously been used to define two different Revolute joints.
    2. Optionally enter a *Radius 1* value.
    3. Optionally enter a *Radius 2* value.
    4. Optionally check or uncheck the **Reverse rotation** option. Unchecking selects the **Belt** option.

  - Select **Belt**.

    1. If the selection list is empty: select two geometric entities of two different parts that have previously been used to define two different Revolute joints.
    2. Optionally enter a *Radius 1* value.
    3. Optionally enter a *Radius 2* value.
    4. Optionally check or uncheck the **Reverse rotation** option. Checking selects the **Gears** option.

6. Optionally check the **Show advanced offsets** check box to fine-tune the placement of each connector relative to its related entity.

  - Two buttons labelled **Offset1** and **Offset2**, each displaying an attachment offset, are added to the dialog.
  - Optionally press the **Offset1** button to open the Placement dialog.
: This allows adjusting the attachment offset of the first connector relative to its related entity.
  - Optionally press the **Offset2** button to open the Placement dialog.
: This allows adjusting the attachment offset of the second connector relative to its related entity.
  - The parts are moved to new offset positions according to their selected entities and the attachment offsets.

7. Press OK to finish the tool.

## Notes

- Each joint connects two parts of an assembly and uses one connector attached to one geometric entity of each part to define how the solver matches them.
- Connectors are local coordinate systems and are marked by a symbol with three axes (X, Y, Z) and a circle representing the XY-plane. By default, they are only visible while the related dialog is open. They remain visible if their visibility is switched on manually.
- For a joint, the second connector is superimposed on the first connector by default and may change its position according to the joint type once other joints are involved.
- Hovering the mouse pointer over a geometric entity in the 3D View, while the dialog is open and fewer than two entities are listed, previews where the connector will be placed once the entity is selected.

## Properties

See also: Property View.

A **Fixed** object is derived from an App FeaturePython object and inherits all its properties. It also has the following additional properties:

### Data

Joint

- Data**Activated** (`Bool`): Indicates if the joint is active.
- Data**Distance** (`Float`): Stores the **Distance** value of a Distance joint. It is also used by the RackPinion and Screw joints to store the **Pitch radius**, and by the Gear and Belt joints to store **Radius1**.
- Data**Distance2** (`Float`): Stores the second distance value of the joint. It is used by the Gear and Belt joints to store **Radius2**.
- Data**Angle** (`Float`): Stores the angle value of an Angle joint.
- Data**Joint Type** (`Enumeration`): The type of the joint. (`Fixed`, `Revolute`, `Cylindrical`, `Slider`, `Ball`, `Distance`, `Parallel`, `Perpendicular`, `Angle`, `RackPinion`, `Screw`, `Gears`, `Belt`)

Joint Connector 1

- Data**Detach1** (`Bool`): Prevents Data**Placement1** from recomputing, enabling custom positioning of the placement.
- Data**Offset1** (`Placement`): The attachment offset of the first connector of the joint.
- Data**Placement1** (`Placement`): The local coordinate system within the object of Data**Reference1** that is used by the joint.
- Data**Reference1** (`XLinkSubHidden`): The first reference of the joint.

Joint Connector 2

- Data**Detach2** (`Bool`): Prevents Data**Placement2** from recomputing, enabling custom positioning of the placement.
- Data**Offset2** (`Placement`): The attachment offset of the second connector of the joint.
- Data**Placement2** (`Placement`): The local coordinate system within the object of Data**Reference2** that is used by the joint.
- Data**Reference2** (`XLinkSubHidden`): The second reference of the joint.

Limits

- Data**Angle Max** (`Float`): The maximum permitted angle between both connector coordinate systems.
- Data**Angle Min** (`Float`): The minimum permitted angle between both connector coordinate systems.
- Data**Enable Angle Max** (`Bool`): Enables the maximum angle limit of the joint.
- Data**Enable Angle Min** (`Bool`): Enables the minimum angle limit of the joint.
- Data**Enable Length Max** (`Bool`): Enables the maximum length limit of the joint.
- Data**Enable Length Min** (`Bool`): Enables the minimum length limit of the joint.
- Data**Length Max** (`Float`): The maximum permitted distance between both connector coordinate systems along their Z-axis.
- Data**Length Min** (`Float`): The minimum permitted distance between both connector coordinate systems along their Z-axis.

CreateJointRigidGroup CreateJointRevolute Assembly Assembly

- **Assembly:** New Assembly, Component, New Part, Solve Assembly, Exploded View, Simulation, Bill of Materials

---

- **Joints:** Toggle Grounded, Fixed Joint, Revolute Joint, Cylindrical Joint, Slider Joint, Ball Joint, Distance Joint, Parallel Joint, Perpendicular Joint, Angle Joint, Rack and Pinion Joint, Screw Joint, Gears Joint, Belt Joint

---

- **Preferences:** Preferences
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
