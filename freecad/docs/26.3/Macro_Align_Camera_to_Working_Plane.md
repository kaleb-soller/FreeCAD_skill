# Macro Align Camera to Working Plane
<!-- source: https://wiki.freecad.org/Macro_Align_Camera_to_Working_Plane | version: 26.3 | category: User_Documentation -->

| Macro Align Camera to Working Plane |
| Description |
|---|
| This macro aligns the camera to the current Draft Working Plane Macro version: 0.1 Last modified: 2017-03-16 FreeCAD version: All Download: ToolBar Icon Author: yorik |
| Author |
|---|
| yorik |
| Download |
|---|
| ToolBar Icon |
| Links |
|---|
| Macros recipes How to install macros |
| Macro Version |
|---|
| 0.1 |
| Date last modified |
|---|
| 2017-03-16 |
| FreeCAD Version(s) |
|---|
| All |
| Default shortcut |
|---|
| *None* |
| See also |
|---|
| Macro Align Working Plane to Camera |
|  |
|---|
|  |

## Description

This macro aligns the camera to the current Draft Working Plane

## Usage

- Set the Draft Working Plane to your liking.
- Run the macro.

## Script

ToolBar Icon

**Macro_Align_Camera_to_Working_Plane.FCMacro**

```
import FreeCAD,FreeCADGui
c = FreeCADGui.ActiveDocument.ActiveView.getCameraNode()
r = FreeCAD.DraftWorkingPlane.getRotation().Rotation.Q
c.orientation.setValue(r)
```
