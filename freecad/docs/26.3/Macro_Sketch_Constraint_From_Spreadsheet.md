# Macro Sketch Constraint From Spreadsheet
<!-- source: https://wiki.freecad.org/Macro_Sketch_Constraint_From_Spreadsheet | version: 26.3 | category: User_Documentation -->

| Macro Sketch Constraint From Spreadsheet |
| Description |
|---|
| Macro which quickly links a sketch constraint (distance, angle, radius, diameter...) or an object property (Length of a Pad...) to a spreadsheet cell, using its alias or its address (e.g. C2). Future changes to the spreadsheet will update the constraint or the property. The macro can also create the aliases for you, with a formula if needed. Just select for example 1 line, 2 points, 2 lines, 1 circle or a constraint, click on a spreadsheet cell and run the macro. Macro version: 02.07 Last modified: 2026/11/29 FreeCAD version: All Download: ToolBar icon Author: 2cv001 |
| Author |
|---|
| 2cv001 |
| Download |
|---|
| ToolBar icon |
| Links |
|---|
| Macros recipes How to install macros |
| Macro Version |
|---|
| 02.07 |
| Date last modified |
|---|
| 2026/11/29 |
| FreeCAD Version(s) |
|---|
| All |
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

Macro which quickly links a sketch constraint (distance, angle, radius, diameter...) or an object property (Length of a Pad...) to a spreadsheet cell, using its alias or its address (e.g. C2). Future changes to the spreadsheet will update the constraint or the property. The macro can also create the aliases for you, from the texts of the cells, with a formula if needed.

Just select for example 1 line, 2 points, 2 lines, 1 circle or a constraint, click on a spreadsheet cell and run the macro. You can select lines, points (ends of a line, centers of circles, origin), axes, circles, arcs of circles, external geometry or an existing constraint.

The macro is available in English and French: it uses the language selected in the FreeCAD preferences. One Ctrl+Z cancels everything the macro did.

Temporary code for external macro link. Do not use this code. This code is used exclusively by Addon Manager. *Link for optional manual installation: Macro*

```

# This code is copied instead of the original macro code
# to guide the user to the online download page.
# Use it if the code of the macro is larger than 64 KB and cannot be included in the wiki
# or if the RAW code URL is somewhere else in the wiki.

from PySide import QtGui, QtCore

diag = QtGui.QMessageBox(QtGui.QMessageBox.Information,
    "Information",
    "This macro must be downloaded from this link\n"
    "\n"
    "https://raw.githubusercontent.com/2cv001/Sketch_Constraint_From_Spreadsheet.FCMacro/refs/heads/main/Sketch_Constraint_From_Spreadsheet.FCMacro" + "\n"
    "\n"
    "Quit this window to access the download page")

diag.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
diag.setWindowModality(QtCore.Qt.ApplicationModal)
diag.exec_()

import webbrowser
webbrowser.open("https://raw.githubusercontent.com/2cv001/Sketch_Constraint_From_Spreadsheet.FCMacro/refs/heads/main/Sketch_Constraint_From_Spreadsheet.FCMacro")

```
https://raw.githubusercontent.com/2cv001/Sketch_Constraint_From_Spreadsheet.FCMacro/refs/heads/main/Sketch_Constraint_From_Spreadsheet.FCMacro

## Usage

### Automatic object creation

If you run the macro and have not yet created a spreadsheet, a body or a sketch, the macro suggests to create them. With the "Open the spreadsheet and the sketch side by side" option checked (the default), it then opens the spreadsheet, puts the sketch in edit mode and shows them side by side (Windows > Tile), so that you can start filling the spreadsheet. The Start page, if open, is closed. This option is remembered for the next time.

### Automatic alias creation

It is not mandatory, but it is better to use aliases in your spreadsheet. The macro can create aliases from texts in cells.
 Two modes:

- a manual mode, where you select yourself the cells with the texts of the aliases,
- and an automatic mode.

#### Automatic mode

An automatic mode where alias are automatically created using a text zone defined by a cell. The zone includes the cell and those below. These texts correspond to the alias name. The alias is created to the right of its text. The designated cell (here A3) is editable in these dialog boxes:

#### Manual mode

To use manual mode don't check the "Automatic alias" option.

### Constraints creation

1) In the sketch being edited, select:

- 1 line: horizontal, vertical or aligned distance, or angle with the X or Y axis,
- 2 points (ends of a line, centers of circles, origin): horizontal, vertical or aligned distance,
- 1 point and 1 axis: horizontal or vertical distance,
- 1 point and 1 line: distance from the point to the line,
- 2 lines: angle between the lines (cell in degrees),
- 1 axis and 1 line: angle with the axis (cell in degrees),
- 1 circle: radius or diameter,
- 1 arc: radius, diameter, opening angle, or distance between its 2 ends,
- or an existing constraint.

A circle selected by its edge gives a distance from its edge; select its center to measure from the center.

2) Click on a spreadsheet cell, with or without an alias, that has a numerical value. If the cell is empty, it gets the current value of the sketch: the constraint is created without moving anything.

3) Run the macro, from the spreadsheet or from the sketch (from the sketch, the cell selected in the last active spreadsheet is used, see the report view).

4) Select the desired type of constraint:

If the cell has an alias, the length property of the constraint will be something like 'Spreadsheet.alias'. Otherwise, something like 'Spreadsheet.D4'.

5) If the constraint causes a conflict in the sketch and the "conflict detection" box is checked, the macro will offer to delete the new constraint:

If you select an existing constraint, you can change its value for a value from a spreadsheet:

The macro can also handle external geometry from another sketch:

To make things even more refined, if, for example, a line is horizontal rather than vertical, when the dialogue box opens, the focus will be on the button for apply a horizontal constraint. If the line is vertical rather than horizontal, the focus will be on the button to apply a vertical constraint. In both cases, simply press the enter key if you are happy with this choice.

The macro also works for Objects properties. If you click, for example, on the Length property of a Pad, and then on a cell with the desired value, the Length property of the pad is automatically modified. Boolean properties (checkboxes) can also be linked: 0 in the cell means unchecked, any other number means checked. Greyed (read only) properties are refused.

### You can use formulas

Write a formula in the text of the alias, after `=`. In this formula, `x` stands for the number typed in the cell on the right of the text. The macro creates the alias and the constraint or the property gets the result of the formula.

Example, with 7 in the cell:

| Text | Alias created | The constraint or property gets |
|---|---|---|
| `Radius = x*2+10` | `Radius_f__x__mul_2_plu_10` | 7 × 2 + 10 = 24 |
| `Center distance = (x+1)/2` | `CenterDistance_f__lp__x__plu_1_rp__div_2` | (7 + 1) / 2 = 4 |
| `Side = x - 1,5` | `Side_f__x__les_1_pt_5` | 7 − 1.5 = 5.5 |

Instead of `x`, you can write `X`, or the word `value` (English), `valeur` (French) or `wert` (German), alone or between `#` (`#value#`). The formula may contain numbers (decimal point or comma), `+ - * /` and parentheses; write `2*x`, not `2x`. Without a valid formula, the whole text gives the name of the alias.

If you change the formula, the alias changes when the aliases are created again. To apply the new formula, run the macro again on each constraint or property that uses it.

Aliases with a formula typed by hand still work. Example of usage:

If your alias is: radius_f__mul_2_plu_1
 The expression will be:
`<<datas>>.radius_f__mul_2_plu_1 *** 2 + 1**`
 Thus, if you have, for instance, the value 5 in the cell, the parameter or dimension will take the value 5 * 2 + 1, which equals 11.

A snippet of the code showing the key words that can be used after `_f_` (f for function):

```
formulaSeparator = '_f_'
dicoFormula = {
    '_x_': value of the cell,
    '_pt_': '.',
    '_div_': '/',
    '_mul_': '*',
    '_plu_': '+',
    '_mor_': '+',
    '_les_': '-',
    '_moi_': '-',
    '_pg_': '(',
    '_lp_': '(',
    '_pd_': ')',
    '_rp_': ')',
}

```

### Radius → diameter

A checkbox lets you divide the value by 2 directly in the formula. This is very handy, for example, when you want to enter a diameter that will be converted into a radius. A typical case is a line in a sketch used as the profile for a revolution.

## Links

- GitHub repository (README in English and French, example files)
- Forum discussion (French)
- Forum discussion (English)
- Macros recipes
- How to install macros
- How to customize toolbars

## Credits

Thanks to openBrain, mario52 and onekk for their help on the code!
 Thanks to Syres for tests, reviews and help in the code.
 Thanks to Roy043 and David69 for the various reviews and improvements to the wiki.
 Thanks to L'ami René for tests and ideas.

## Script

ToolBar Icon

### Code

ver 02.07 2026/11/29 by 2cv001 **Macro_Sketch_Constraint_From_Spreadsheet.FCMacro**

#### Download

Download latest version of the macro
