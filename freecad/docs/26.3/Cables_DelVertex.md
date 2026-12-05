# Cables DelVertex
<!-- source: https://wiki.freecad.org/Cables_DelVertex | version: 26.3 | category: User_Documentation -->

AddVertex AttachVertex Cables

| Cables DelVertex |
| Menu location |
|---|
| Cable Wires → Delete Vertex |
| Workbenches |
|---|
| Cables |
| Default shortcut |
|---|
| WD |
| Introduced in version |
|---|
| 0.1.0 |
| See also |
|---|
| Cables AddVertex |
|  |

## Description

The Delete Vertex deletes an existing vertex from WireFlex object. It preserves proper assignment of existing attachments of wire vertexes. It can be used interchangeably with the "Delete point" command from Cables Edit, see the WireFlex Description.

## Usage

1. Select one mid vertex of an existing WireFlex object in the 3D View.
2. Delete selected vertex of **WireFlex** by one of these methods:

  - Press the Delete Vertex button.
  - Select the **Cable Wires →  Delete Vertex** option from the menu.
  - Right-click in the Tree View or the 3D View and select the **Cable Wires →  Delete Vertex** option from the context menu.

Only mid vertexes can be deleted with this tool. First and last vertex (Vrtx_start and Vrtx_end) cannot be deleted. The position of remaining vertexes can be edited later with Draft Edit command or attached to other objects with Attach Vertex.

## Notes

- From version 0.2.0 this command can also be executed using node context menu in Cables Edit command
- See the WireFlex Description and WireFlex Usage for the details how to use WireFlex

AddVertex AttachVertex Cables
