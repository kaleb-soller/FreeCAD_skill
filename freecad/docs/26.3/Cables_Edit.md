# Cables Edit
<!-- source: https://wiki.freecad.org/Cables_Edit | version: 26.3 | category: User_Documentation -->

CompoundPath Profile Cables

| Cables Edit |
| Menu location |
|---|
| Cable Wires → Edit |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| DE |
| Introduced in version |
|---|
| 0.2.0 |
| See also |
|---|
| Cables WireFlex |
|  |

## Description

The Cables Edit command is an extended version of the Draft Edit command which is compatible with the WireFlex objects. It preserves all properties of **WireFlex** (especially points attachments) while adding or removing vertexes. Editing can be performed with non zero **Fillet Radius** property and with any value of **Path Type** property. While in **Cables Edit** mode, all **WireFlex** editing commands can be executed using node or edge context menu: Add Vertex, Delete Vertex, Attach Vertex, Remove Vertex Attachment.

The **Cables Edit** command was not available in Cables Workbench version 0.1.4 and earlier.

## Usage

1. Optionally select one or more WireFlex objects (Cable or CableConduit objects may also be selected). Note that although multiple objects can be in Cables Edit mode, objects can only be edited one at a time.
2. There are several ways to invoke the command:

  - If you have not yet selected an object: double-click an object in the Tree View. This only works for WireFlex objects.
  - Press the Edit button.
  - Select the **Cable Wires →  Edit** command from the menu.
  - Use the keyboard shortcut: D then E.
  - For a single object: right-click in the Tree View or the 3D View and select the **Cable Wires →  Edit** option from the context menu.

The next steps and options are the same as in Draft Edit.

## Notes

- Do not use Draft Edit command to edit **WireFlex** objects. It can destroy proper order of point attachments and cause errors and unexpected behaviour of these objects.
- When the command is executed on objects: Cable or CableConduit, those objects become transparent during editing, allowing the preview of the WireFlex lines that must have the status: visible (introduced in version 0.4.0).

## Options

The basic options are the same as in Draft Edit. Context menu for node or edge is invoked using the same method as in **Draft Edit**.

Here are the node or edge context menu specific only for WireFlex.

1. Node context menu: `Attach point` - AttachVertex command is executed. One external vertex has to be selected first and then keeping the CTRL pressed use the `Attach point` context menu (e.g. by holding down ALT key and clicking or double clicking the node). This option is visible only for not attached point.
2. Node context menu: `Remove point attachment` - RemoveVertexAttachment command is executed. This option is visible only for attached point.
3. Edge context menu: `Make edge horizontal` - Makes the edge horizontal by moving the vertex which is closer to the mouse cursor.
4. Edge context menu: `Make edge vertical` - Makes the edge vertical by moving the vertex which is closer to the mouse cursor.
5. Edge context menu: `Make edge coaxial` - Makes the edge coaxial to adjacent edge by moving the vertex which is closer to the mouse cursor (introduced in version 0.3.0).

CompoundPath Profile Cables
