# Robot tutorial
<!-- source: https://wiki.freecad.org/Robot_tutorial | version: 26.3 | category: User_Documentation -->

| Tutorial |
| Topic |
|---|
| Robot Workbench |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
|  |
| Authors |
|---|
| r-frank |
| FreeCAD version |
|---|
| 0.16.6703 |
| Example files |
|---|
|  |
| See also |
|---|
| *None* |
|  |

## Introduction

This tutorial is here to teach you how to use the Robot Workbench to simulate a robot cell set-up.

Final result of this tutorial

## Before you begin

This tutorial is written for FreeCAD Version 0.16.6703 or higher. So if you don't have FreeCAD on your computer go to the Download page and do the installation.

This tutorial is targeting on the use of industrial robots and not mobile or service robots (see wikipedia's entry on modern robots).

## Setting up the scene

1. Switch to the Robot Workbench
2. Create a new document by choosing File →  New from the top menu
3. Insert a Kuka IR500 robot into the scene by choosing Robot → Insert Robots → Kuka IR500 from the top menu
4. Change to axonometric view by clicking on the  button
5. Zoom to fit all by clicking on FitAll button
6. Save your file ...

## Setting up a trajectory

1. Switch to the Robot Workbench
2. Activate the model-tab in the tree view by clicking on it
3. Create a new trajectory by clicking on the Robot CreateTrajectory button
4. Select the robot in the tree view
5. Set home position for robot by clicking on Robot_SetHomePos
6. Switch to the Task Panel
7. By using the sliders change robot position
8. When robot and trajectory are selected in tree view clicking on Robot InsertWaypoint will insert the way-point in the trajectory
9. Each way-point is shown with a yellow cross, the waypoints are connected with orange lines
10. Define at least three different way points and insert them in the trajectory

## Simulating robot movement

1. Select robot and trajectory in tree view
2. Select simulation by clicking on Robot Simulate
3. Click on Play  ▶ button
4. Watch simulation
Robot

- **Robot toolbar:** Place Robot, Trajectory, Insert in Trajectory, Insert in Trajectory (vertex), Edge to Trajectory, Dress-Up Trajectory, Trajectory Compound, Set Home Position, Move to Home, Simulate Trajectory

- **Export tools:** Kuka Compact Subroutine, Kuka Full Subroutine

- **Other tools:** Tool, Set Default Orientation, Set Default Values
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
