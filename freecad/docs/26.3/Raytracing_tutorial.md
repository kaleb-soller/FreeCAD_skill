# Raytracing tutorial
<!-- source: https://wiki.freecad.org/Raytracing_tutorial | version: 26.3 | category: User_Documentation -->

## Raytracing Workbench
The Raytracing Workbench is no longer included after version 0.20. For current FreeCAD versions, use the external Render Workbench, which can be installed through the Addon Manager. This tutorial is kept for users of FreeCAD 0.16 through 0.20 and as a legacy workflow reference.

| Tutorial |
| Topic |
|---|
| Raytracing |
| Level |
|---|
| Beginner |
| Time to complete |
|---|
| 10 minutes + Render time |
| Authors |
|---|
| Drei |
| FreeCAD version |
|---|
| 0.16 to 0.20 |
| Example files |
|---|
|  |
| See also |
|---|
| *None* |
|  |

## Introduction

This tutorial is meant to introduce the reader to the basic workflow of the Raytracing Workbench, as well as most of the tools that are available to create a rendered image. **Note** that the Raytracing Workbench is obsolete and no longer bundled with FreeCAD after version 0.20. For current FreeCAD versions, use the newer Render Workbench, available via the Addon Manager.

## Requirements

- FreeCAD version 0.16 to 0.20 with the Raytracing Workbench available
- POV-Ray and/or LuxRender is installed on the system
- In the case of POV-Ray, it's not enough to have just the binary executable in place, but it also ***requires*** the installation of ***supporting files***. In Ubuntu, these are provided by the Recommends-flagged package povray-includes. Potential issues have also been seen with Linux installations requiring local configuration files to be manually created in a user's home folder, as discussed here.
- In the case of POV-Ray, installation of psicofil's macro is recommended
- The reader has the basic knowledge to use the Part and PartDesign Workbenches

## Procedure

### Modeling

In this example a Cube is used as the study object, but models created in the Part or PartDesign Workbenches can be used instead.

1. Create a new document
2. Activate the Part Workbench
3. Create a Cube. You are free to change its properties in any way.

Now we have a model with which to work.

### Preparing for the render

1. Switch to the Raytracing Workbench
2. Change your View to **Perspective**. Go to **View** menu and select **Perspective**.
3. Set the location for the renderer. Go to the **Edit** menu and select **Preferences**. Click on **Raytracing** and set the location to the executable.
4. Set the size of the rendered image. Go to the **Edit** menu and select **Preferences**. Click on **Raytracing** and set the desired image size.

#### POV-Ray

1. Select New PovRay project. From the dropdown menu pick **RadiosityNormal**

#### LuxRender

1. Select New LuxRender project. From the dropdown menu pick **LuxClassic**

### Setting the camera position

1. Position the **3D View** to the desired location and distance from the model. In this case we will use the **Axonometric View**.
2. Select the **Project Folder** from the **Tree View**
3. Select Reset camera

### Importing the model

1. Select the model to render.
2. Select Insert part

### Running the Renderer

1. Select Render.
2. Set the path to which the image will be stored.
3. Wait for the rendering to finish. This may take a while.

### Viewing the results

FreeCAD will immediately open the image after the render is finished.

We are now finished with the basic workflow for the Raytracing workbench.

Raytracing

- **Tools:** New PovRay project, New LuxRender project, Insert part, Reset camera, Export project, Render

- **Utilities:** Export view to povray, Export camera to povray, Export part to povray

---

- **Additional:** Preferences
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
