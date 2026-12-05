# Sandbox:Simbioz
<!-- source: https://wiki.freecad.org/Sandbox%3ASimbioz | version: 26.3 | category: User_Documentation -->

Warning: This is my sandbox where I test things
 To not edit

| Tutorial |
| Topic |
|---|
| Placement |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 5 minutes |
| Authors |
|---|
| Simbioz |
| FreeCAD version |
|---|
| 0.19 or above |
| Example files |
|---|
| [none] |
| See also |
|---|
| *None* |
|  |

## How to change the origin of a part

This brief tutorial will teach you how to change the origin coordinates of a part to a given location.

## Pre-requisites

1. FreeCAD 0.19 or later
2. Lattice 2 WB
3. Basic FreeCAD Gui understanditg

## Changing Placement

Assuming you have already created a Part with the Part Workbench, you now want to change it's origin coordinates to somewhere else on/within the part.

Go to the Lattice2 Workbench and create an Attachable Placement, select where you want the new origin to be located, the Part EditAttachment utility will appear.

 object and select an attachment mode in the attachment tab.

1. create an attached placement. attach it to your object, so that it is the origin you want. 2. create a new placement, "XY plane" 3. select the object, the attached placement, and "XY plane" placement, and apply "Populate with copies: moved object" command. -> done, a moved copy of the object is created.

## Run a python script

`exec(open("/path/foo.py").read()) `

```
exec(open("/path/foo.py").read())

```

## Useful links

Mediawiki Links
Formatting
Collapsible elements

## collabsed
Collapsed text:

This text is collapsed.
