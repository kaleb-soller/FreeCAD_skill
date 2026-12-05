# Fasteners Flip
<!-- source: https://wiki.freecad.org/Fasteners_Flip | version: 26.3 | category: User_Documentation -->

Move Fasteners

| Fasteners Flip |
| Menu location |
|---|
| Fasteners → Invert fastener |
| Workbenches |
|---|
| Fasteners |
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

The **Fasteners Flip** command inverts the orientation of attached fasteners by changing their Data**Invert** property.

## Usage

1. Select one or more attached fasteners. The selection may include unattached fasteners, but these will not be flipped. See Notes.
2. There are several ways to invoke the command:

  - Press the Invert fastener button.
  - Select the **Fasteners →  Invert fastener** option from the menu.

3. The orientation of the selected attached fasteners is inverted.

## Notes

- The Data**Invert** property is ignored for unattached fasteners and they cannot be flipped with this command. To flip them their Data**Placement** should be changed, for example with the Std TransformManip command.

Move Fasteners Fasteners

- Invert fastener, Move fastener, Simplify shape, Restore fasteners, Match for tap hole, Match for pass hole, Generate BOM, Screw calculator, 3D Print Settings, Change fastener parameters, Search Fasteners
