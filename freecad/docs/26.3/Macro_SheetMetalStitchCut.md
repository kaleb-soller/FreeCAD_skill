# Macro SheetMetalStitchCut
<!-- source: https://wiki.freecad.org/Macro_SheetMetalStitchCut | version: 26.3 | category: User_Documentation -->

| Macro SheetMetalStitchCut |
| Description |
|---|
| Creates evenly spaced stitch cuts along a selected line in a sketch, with configurable spacing and cut width, to prepare sheet-metal patterns for hand folding. Macro version: 1.2.1 Last modified: 2026-03-04 FreeCAD version: 1.0.2 Download: ToolBar Icon Author: John Hyslop |
| Author |
|---|
| John Hyslop |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Github repository Macros recipes How to install macros |
| Macro Version |
|---|
| 1.2.1 |
| Date last modified |
|---|
| 2026-03-04 |
| FreeCAD Version(s) |
|---|
| 1.0.2 |
| Default shortcut |
|---|
| *None* |
| See also |
|---|
| *None* |
|  |
|---|
|  |

## Description

The **StitchCut** macro creates evenly spaced stitch cuts along a selected straight line in a sketch. It is designed primarily for preparing sheet-metal flat patterns that can be folded by hand.

This macro is available in the Addon Manager.

## Features

- Start and end offsets from the edges of the selected line.
- Adjustable gap between cuts.
- User-defined number of cuts.
- Automatic calculation of cut length based on the selected line and input parameters.
- Optional cut width:

  - A width of 0 creates single-line cuts.
  - A width greater than 0 creates cuts with the specified width.

- Inserts the generated cut geometry directly into the active sketch.
- Saves user settings between runs using FreeCAD's persistent configuration system.
- Uses a document transaction to support undo operations.

## Requirements

- FreeCAD 1.0.2 or later.
- A sketch containing a straight line to modify.

## Usage

1. Open the sketch and enter edit mode.
2. Select exactly one straight line in the sketch.
3. Run the StitchCut macro.
4. Configure the following parameters in the dialog:

  1. Start and end offsets.
  2. Gap between cuts.
  3. Number of cuts.
  4. Cut width (0 for single-line cuts).

5. Review the calculated cut length.
6. Confirm the dialog to apply the stitch cuts.

The macro removes the original selected line and inserts the generated stitch-cut geometry into the sketch.

## Author

John Hyslop

## License

Free for personal, educational, and commercial use. Please credit the author when using this macro.

## Version Information

- Macro version: 1.2.1
- Macro metadata date: 4 March 2026
- FreeCAD requirement: 1.0.2 or later
- Status declared in macro metadata: Stable

## Revision History

- **Version 1.2.1 (4 March 2026):** Version and compatibility information declared in the macro metadata. A detailed changelog for this version is not available in the inspected README.
- **Version 1.1 (February 2026):** Added persistent configuration, cut-width options, improved numeric input handling, and undo transaction support.
- **Version 1.0 (March 2025):** Initial release.

## Script

**SheetMetalStitchCut.FCMacro**

SheetMetalStitchCut.FCMacro
